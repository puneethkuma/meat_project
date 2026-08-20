import json

import requests
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from accounts.models import Branch, User, resolve_branch_for_location

from .icon_svgs import get_icon_svg
from .models import Notification, Order, OrderItem, Product


def _merchant_order_id(order):
    """The order id we hand to PhonePe as merchantOrderId — also used to
    look the order back up on the status-check call."""
    return f"MB{order.id}"


def _phonepe_access_token():
    """Fetches a fresh PhonePe OAuth token. Returns None on any failure
    so callers can fail gracefully instead of raising."""
    try:
        res = requests.post(
            f"{settings.PHONEPE_AUTH_API}/v1/oauth/token",
            data={
                "client_id": settings.PHONEPE_CLIENT_ID,
                "client_secret": settings.PHONEPE_CLIENT_SECRET,
                "client_version": settings.PHONEPE_CLIENT_VERSION,
                "grant_type": "client_credentials",
            },
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            timeout=15,
        )
        data = res.json()
    except (requests.RequestException, ValueError):
        return None
    return data.get("access_token")


def index(request):
    """Renders the MeatBox landing page (static UI, unchanged design)."""
    branches = Branch.objects.filter(is_active=True)
    return render(request, "store/index.html", {"branches": branches})


@login_required
def notifications_list(request):
    """JSON feed behind the notification bell — the most recent
    notifications for the signed-in user (customer or branch manager),
    newest first."""
    notes = Notification.objects.filter(recipient=request.user).order_by(
        "-created_at"
    )[:30]
    data = [
        {
            "id": note.id,
            "message": note.message,
            "order_id": note.order_id,
            "is_read": note.is_read,
            "created_at": timezone.localtime(note.created_at).strftime(
                "%d %b, %I:%M %p"
            ),
        }
        for note in notes
    ]
    unread_count = Notification.objects.filter(
        recipient=request.user, is_read=False
    ).count()
    return JsonResponse({"ok": True, "notifications": data, "unread_count": unread_count})


@login_required
@require_POST
def notifications_mark_read(request):
    """Marks all of the signed-in user's notifications read — called
    when they open the bell dropdown."""
    Notification.objects.filter(recipient=request.user, is_read=False).update(
        is_read=True
    )
    return JsonResponse({"ok": True})


@login_required
def my_orders(request):
    """The 'My Orders' page — a dedicated order-history page for the
    signed-in customer (replaces the old notification-style dropdown),
    newest first, with current delivery status and a one-click 'Repeat'
    per order."""
    if not request.user.is_customer:
        messages.error(request, "Only customer accounts have order history.")
        return redirect(reverse("store:index"))

    orders_qs = (
        Order.objects.filter(customer=request.user)
        .select_related("branch", "delivery_person")
        .prefetch_related("items", "items__product")
        .order_by("-created_at")
    )

    orders = []
    for order in orders_qs:
        line_items = []
        repeat_cart = {}
        for item in order.items.all():
            product = item.product
            line_items.append(
                {
                    "name": item.product_name,
                    "meta": product.meta if product else "",
                    "quantity": item.quantity,
                    "unit_price": item.unit_price,
                    "line_total": item.line_total,
                    "icon_svg": get_icon_svg(product.icon if product else None),
                }
            )
            if product is not None:
                repeat_cart[product.id] = repeat_cart.get(product.id, 0) + item.quantity

        orders.append(
            {
                "id": order.id,
                "shipment_id": _merchant_order_id(order),
                "status": order.status,
                "status_display": order.get_status_display(),
                "branch": order.branch.name,
                "total_amount": order.total_amount,
                "payment_method": order.get_payment_method_display(),
                "payment_status": order.payment_status,
                "payment_status_display": order.get_payment_status_display(),
                "delivery_person": (
                    order.delivery_person.get_full_name() or order.delivery_person.username
                    if order.delivery_person
                    else None
                ),
                "items": line_items,
                "created_at": timezone.localtime(order.created_at),
                "delivered_at": (
                    timezone.localtime(order.delivered_at) if order.delivered_at else None
                ),
                "repeat_cart_json": json.dumps(repeat_cart),
                "can_repeat": bool(repeat_cart),
            }
        )

    return render(request, "store/orders.html", {"orders": orders})


def _pick_delivery_person(branch):
    """Least-busy delivery person in the branch (fewest orders that
    aren't yet delivered). Returns None if the branch has no riders."""
    riders = User.objects.filter(role=User.Role.DELIVERY_PERSON, branch=branch)
    best = None
    best_load = None
    for rider in riders:
        load = rider.deliveries.exclude(status=Order.Status.DELIVERED).count()
        if best_load is None or load < best_load:
            best, best_load = rider, load
    return best


@login_required
@require_POST
def checkout(request):
    """Creates a real Order (+ OrderItems) from the cart the customer
    built in the browser, routes it to the branch they picked, and
    auto-assigns the least-busy delivery person at that branch."""
    if not request.user.is_customer:
        return JsonResponse(
            {"ok": False, "error": "Only customer accounts can place orders."}, status=403
        )

    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({"ok": False, "error": "Invalid request."}, status=400)

    items = payload.get("items") or []
    # NOTE: branch_id is intentionally never read from the request here —
    # branch assignment must happen on the backend (see resolve_branch_for_location
    # below), not be trusted from the frontend.
    pincode = (payload.get("pincode") or "").strip()
    address = (payload.get("address") or "").strip()
    phone = (payload.get("phone") or "").strip()
    payment_method = (payload.get("payment_method") or "").strip().upper()

    if not items:
        return JsonResponse({"ok": False, "error": "Your box is empty."}, status=400)
    if not pincode:
        return JsonResponse({"ok": False, "error": "Please add your delivery pincode/area."}, status=400)
    if not address:
        return JsonResponse({"ok": False, "error": "Please add a delivery address."}, status=400)
    if not phone:
        return JsonResponse({"ok": False, "error": "Please add a contact phone number."}, status=400)

    if payment_method not in Order.PaymentMethod.values:
        return JsonResponse({"ok": False, "error": "Please choose a payment method."}, status=400)

    # Backend-only branch routing: match the pincode (falling back to the
    # free-text address) against the ServiceArea map — never trust a
    # branch chosen client-side.
    branch = resolve_branch_for_location(pincode, address)
    if branch is None:
        return JsonResponse(
            {
                "ok": False,
                "error": "Sorry, we don't deliver to that pincode/area yet. "
                "Please check your pincode or try a nearby landmark.",
            },
            status=400,
        )

    order = Order.objects.create(
        customer=request.user,
        branch=branch,
        delivery_address=address,
        contact_phone=phone,
        payment_method=payment_method,
    )

    total = 0
    created_any = False
    for item in items:
        product_id = item.get("id")
        try:
            qty = int(item.get("qty", 0))
        except (TypeError, ValueError):
            qty = 0
        if qty <= 0:
            continue
        try:
            product = Product.objects.get(id=product_id, is_active=True)
        except Product.DoesNotExist:
            continue
        OrderItem.objects.create(
            order=order,
            product=product,
            product_name=product.name,
            unit_price=product.price,
            quantity=qty,
        )
        total += product.price * qty
        created_any = True

    if not created_any:
        order.delete()
        return JsonResponse({"ok": False, "error": "None of the items in your box are available."}, status=400)

    order.total_amount = total
    order.payment_status = Order.PaymentStatus.PENDING

    rider = None
    if payment_method == Order.PaymentMethod.COD:
        # Cash on Delivery: nothing to charge now, so we can assign a
        # rider straight away. Payment stays PENDING until collected
        # at the door.
        rider = _pick_delivery_person(branch)
        if rider is not None:
            order.delivery_person = rider
            order.status = Order.Status.ASSIGNED
            order.assigned_at = timezone.now()

    order.save()

    if payment_method == Order.PaymentMethod.PHONEPE:
        # Don't assign a rider or reveal a receipt yet — the browser
        # still needs to complete payment on PhonePe's checkout page.
        # The frontend redirects here once it sees payment_required.
        return JsonResponse(
            {
                "ok": True,
                "order_id": order.id,
                "payment_required": True,
                "payment_url": reverse("store:pay", args=[order.id]),
            }
        )

    return JsonResponse(
        {
            "ok": True,
            "order_id": order.id,
            "branch": branch.name,
            "status": order.get_status_display(),
            "assigned_to": str(rider) if rider else None,
            "total_amount": str(order.total_amount),
            "payment_method": order.get_payment_method_display(),
            "payment_status": order.get_payment_status_display(),
            "payment_reference": order.payment_reference,
            "transaction_id": order.transaction_id,
        }
    )


@login_required
def pay(request, order_id):
    """Kicks off a PhonePe payment for a PENDING order: gets an OAuth
    token, opens a PG_CHECKOUT session, and hands the browser off to
    PhonePe's hosted checkout page via pay.html."""
    order = get_object_or_404(Order, id=order_id, customer=request.user)

    if order.payment_method != Order.PaymentMethod.PHONEPE:
        messages.error(request, "This order doesn't require online payment.")
        return redirect("store:index")
    if order.payment_status == Order.PaymentStatus.PAID:
        messages.info(request, "This order has already been paid for.")
        return redirect("store:index")

    token = _phonepe_access_token()
    if token is None:
        messages.error(request, "Payment authentication failed. Please try again.")
        return redirect("store:index")

    redirect_url = (
        f"{settings.PHONEPE_REDIRECT_BASE_URL}"
        f"{reverse('store:payment_return', args=[order.id])}"
    )

    try:
        response = requests.post(
            f"{settings.PHONEPE_PG_API}/checkout/v2/pay",
            json={
                "merchantOrderId": _merchant_order_id(order),
                "amount": int(order.total_amount * 100),
                "paymentFlow": {
                    "type": "PG_CHECKOUT",
                    "merchantUrls": {"redirectUrl": redirect_url},
                },
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"O-Bearer {token}",
            },
            timeout=15,
        )
        data = response.json()
    except (requests.RequestException, ValueError):
        data = {}

    if "redirectUrl" in data:
        return render(request, "store/pay.html", {"output_url": data["redirectUrl"]})

    messages.error(request, "Unable to start payment right now. Please try again.")
    return redirect("store:index")


@login_required
def payment_return(request, order_id):
    """PhonePe redirects the customer's browser here once checkout is
    done. We independently verify the final state with a status call
    (never trust the redirect alone) before marking the order paid."""
    order = get_object_or_404(Order, id=order_id, customer=request.user)

    token = _phonepe_access_token()
    if token is None:
        order.payment_status = Order.PaymentStatus.FAILED
        order.save(update_fields=["payment_status"])
        return render(request, "store/payment_failed.html")

    try:
        status_res = requests.get(
            f"{settings.PHONEPE_PG_API}/checkout/v2/order/"
            f"{_merchant_order_id(order)}/status",
            headers={
                "Content-Type": "application/json",
                "Authorization": f"O-Bearer {token}",
            },
            timeout=15,
        )
        data = status_res.json()
    except (requests.RequestException, ValueError):
        order.payment_status = Order.PaymentStatus.FAILED
        order.save(update_fields=["payment_status"])
        return render(request, "store/payment_failed.html")

    if data.get("state") == "COMPLETED":
        if order.payment_status != Order.PaymentStatus.PAID:
            order.payment_status = Order.PaymentStatus.PAID
            order.transaction_id = data.get("orderId", "")
            order.paid_at = timezone.now()
            if order.delivery_person is None:
                rider = _pick_delivery_person(order.branch)
                if rider is not None:
                    order.delivery_person = rider
                    order.status = Order.Status.ASSIGNED
                    order.assigned_at = timezone.now()
            order.save()
        messages.success(request, "Payment successful — your box is on its way!")
        return redirect(f"{reverse('store:index')}?order_paid=1")

    order.payment_status = Order.PaymentStatus.FAILED
    order.save(update_fields=["payment_status"])
    return render(request, "store/payment_failed.html")

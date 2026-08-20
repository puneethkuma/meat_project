import json

import requests
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from accounts.models import Branch, User

from .models import Notification, Order, OrderItem, Product


def index(request):
    """Renders the MeatBox landing page (static UI, unchanged design)."""
    branches = Branch.objects.filter(is_active=True)

    # A logged-in customer may have "Delivered" (or other) notices
    # queued for them from a delivery person marking their order —
    # show those once, then mark them read.
    if request.user.is_authenticated and request.user.is_customer:
        pending_notifications = Notification.objects.filter(
            recipient=request.user, is_read=False
        )
        for note in pending_notifications:
            messages.success(request, note.message)
        pending_notifications.update(is_read=True)

    return render(request, "store/index.html", {"branches": branches})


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
    branch_id = payload.get("branch_id")
    address = (payload.get("address") or "").strip()
    phone = (payload.get("phone") or "").strip()
    payment_method = (payload.get("payment_method") or "").strip().upper()

    if not items:
        return JsonResponse({"ok": False, "error": "Your box is empty."}, status=400)
    if not address:
        return JsonResponse({"ok": False, "error": "Please add a delivery address."}, status=400)
    if not phone:
        return JsonResponse({"ok": False, "error": "Please add a contact phone number."}, status=400)

    if payment_method not in Order.PaymentMethod.values:
        return JsonResponse({"ok": False, "error": "Please choose a payment method."}, status=400)

    try:
        branch = Branch.objects.get(id=branch_id, is_active=True)
    except (Branch.DoesNotExist, ValueError, TypeError):
        return JsonResponse({"ok": False, "error": "Please select a valid branch."}, status=400)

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

    # Both methods start out PENDING: Cash on Delivery stays that way
    # until the rider collects payment at the door, while PhonePe orders
    # move to PAID only once phonepe_payment_return() confirms a
    # COMPLETED payment with the gateway itself.
    order.payment_status = Order.PaymentStatus.PENDING

    # Auto-assign to whichever delivery person at this branch has the
    # fewest active deliveries right now.
    rider = _pick_delivery_person(branch)
    if rider is not None:
        order.delivery_person = rider
        order.status = Order.Status.ASSIGNED
        order.assigned_at = timezone.now()

    order.save()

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


# =========================
# PHONEPE PAYMENT GATEWAY
# =========================

def _phonepe_get_token():
    """Fetches a fresh OAuth token from PhonePe for server-to-server calls."""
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
    res.raise_for_status()
    return res.json().get("access_token")


@login_required
def pay_with_phonepe(request, order_id):
    """Starts a PhonePe Checkout session for a pending order and hands
    the browser the redirect token via pay.html, which opens PhonePe's
    hosted checkout."""
    order = get_object_or_404(Order, id=order_id, customer=request.user)

    if order.payment_method != Order.PaymentMethod.PHONEPE:
        messages.error(request, "This order isn't set up for PhonePe payment.")
        return redirect("store:index")

    if order.payment_status == Order.PaymentStatus.PAID:
        messages.success(request, "This order is already paid.")
        return redirect("profile")

    try:
        token = _phonepe_get_token()
        if not token:
            raise ValueError("PhonePe did not return an access token")

        response = requests.post(
            f"{settings.PHONEPE_PG_API}/checkout/v2/pay",
            json={
                "merchantOrderId": str(order.id),
                "amount": int(order.total_amount * 100),  # rupees -> paise
                "paymentFlow": {
                    "type": "PG_CHECKOUT",
                    "merchantUrls": {
                        "redirectUrl": (
                            f"{settings.PHONEPE_REDIRECT_BASE_URL}"
                            f"/payment-return/{order.id}/"
                        )
                    },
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
        messages.error(request, "Unable to reach PhonePe right now. Please try again.")
        return redirect("store:payment_failed", order_id=order.id)

    redirect_token_url = data.get("redirectUrl")
    if not redirect_token_url:
        messages.error(request, "Unable to start your PhonePe payment.")
        return redirect("store:payment_failed", order_id=order.id)

    if data.get("orderId"):
        order.payment_reference = data["orderId"]
        order.save(update_fields=["payment_reference"])

    return render(request, "store/pay.html", {"outputurl": redirect_token_url})


@login_required
def phonepe_payment_return(request, order_id):
    """PhonePe sends the customer's browser back here once they finish
    (or abandon) checkout. The final state is always re-verified with
    PhonePe's status API rather than trusted from the redirect alone."""
    order = get_object_or_404(Order, id=order_id, customer=request.user)

    try:
        token = _phonepe_get_token()
        if not token:
            raise ValueError("PhonePe did not return an access token")

        status_res = requests.get(
            f"{settings.PHONEPE_PG_API}/checkout/v2/order/{order.id}/status",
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
        return redirect("store:payment_failed", order_id=order.id)

    if data.get("state") == "COMPLETED":
        # Idempotency guard — PhonePe (or the customer, via back/refresh)
        # can land here more than once for the same order.
        if order.payment_status != Order.PaymentStatus.PAID:
            order.payment_status = Order.PaymentStatus.PAID
            order.transaction_id = data.get("orderId", "")
            order.paid_at = timezone.now()
            order.save(update_fields=["payment_status", "transaction_id", "paid_at"])
        messages.success(request, "Payment successful — your box is on its way!")
        return redirect("profile")

    order.payment_status = Order.PaymentStatus.FAILED
    order.save(update_fields=["payment_status"])
    return redirect("store:payment_failed", order_id=order.id)


def payment_failed(request, order_id):
    """Simple 'payment didn't go through' page with a retry link."""
    order = get_object_or_404(Order, id=order_id)
    return render(request, "store/failed.html", {"order": order})

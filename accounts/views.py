import random
import re
from datetime import timedelta

from django.contrib import messages
from django.contrib.auth import get_user_model, login as auth_login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.utils import timezone
from django.views.decorators.http import require_POST

from .decorators import dashboard_url_for_role, role_required
from .forms import ProfileForm
from .models import Branch, User

UserModel = get_user_model()

OTP_SESSION_PHONE = "otp_phone"
OTP_SESSION_CODE = "otp_code"
OTP_SESSION_EXPIRES = "otp_expires"
OTP_VALID_SECONDS = 300  # 5 minutes


class RoleAwareLoginView(LoginView):
    """Staff (Branch Manager / Delivery Person / Super Admin) sign-in.
    Deliberately not linked from the public storefront — customers use
    the phone/OTP flow at /login/ instead."""

    template_name = "accounts/staff_login.html"
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse(dashboard_url_for_role(self.request.user.role))


def _generate_otp():
    return f"{random.randint(0, 999999):06d}"


def _is_ajax(request):
    """True for the fetch() calls made by the on-page sign-in modal.
    The standalone /login/ page (no-JS fallback / staff deep-links)
    keeps working exactly as before via normal form posts + redirects."""
    return request.headers.get("X-Requested-With") == "XMLHttpRequest"


def customer_login(request):
    """
    Single-page 'Sign In / Sign Up' for customers: enter a mobile
    number, receive an OTP, enter the OTP to be signed in — creating a
    new customer account automatically the first time a number is used.

    There's no SMS gateway wired up, so the OTP is shown on-screen via
    a message instead of actually being texted (clearly labelled as a
    demo code).

    Also usable from the storefront's inline sign-in modal: requests
    sent with header X-Requested-With: XMLHttpRequest get a JSON reply
    instead of a redirect/re-render, so the customer never leaves the
    page they were browsing.
    """
    ajax = _is_ajax(request)

    if request.user.is_authenticated:
        if ajax:
            return JsonResponse({"ok": True, "authenticated": True})
        return redirect(reverse(dashboard_url_for_role(request.user.role)))

    otp_phone = request.session.get(OTP_SESSION_PHONE)

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "send_otp":
            phone = re.sub(r"\D", "", request.POST.get("phone", ""))
            if len(phone) != 10:
                error = "Enter a valid 10-digit mobile number."
                if ajax:
                    return JsonResponse({"ok": False, "error": error})
                messages.error(request, error)
                return render(request, "accounts/login.html", {"otp_phone": None})

            code = _generate_otp()
            request.session[OTP_SESSION_PHONE] = phone
            request.session[OTP_SESSION_CODE] = code
            request.session[OTP_SESSION_EXPIRES] = (
                timezone.now() + timedelta(seconds=OTP_VALID_SECONDS)
            ).isoformat()
            info = f"Demo mode — your OTP is {code} (valid 5 minutes)."
            if ajax:
                return JsonResponse({"ok": True, "step": "otp", "phone": phone, "message": info})
            messages.info(request, info)
            return render(request, "accounts/login.html", {"otp_phone": phone})

        if action == "resend_otp" and otp_phone:
            code = _generate_otp()
            request.session[OTP_SESSION_CODE] = code
            request.session[OTP_SESSION_EXPIRES] = (
                timezone.now() + timedelta(seconds=OTP_VALID_SECONDS)
            ).isoformat()
            info = f"Demo mode — your new OTP is {code} (valid 5 minutes)."
            if ajax:
                return JsonResponse({"ok": True, "step": "otp", "phone": otp_phone, "message": info})
            messages.info(request, info)
            return render(request, "accounts/login.html", {"otp_phone": otp_phone})

        if action == "change_number":
            for key in (OTP_SESSION_PHONE, OTP_SESSION_CODE, OTP_SESSION_EXPIRES):
                request.session.pop(key, None)
            if ajax:
                return JsonResponse({"ok": True, "step": "phone"})
            return render(request, "accounts/login.html", {"otp_phone": None})

        if action == "verify_otp" and otp_phone:
            entered = request.POST.get("otp", "").strip()
            expires_raw = request.session.get(OTP_SESSION_EXPIRES)
            expired = not expires_raw or timezone.now() > timezone.datetime.fromisoformat(expires_raw)

            if expired:
                error = "That OTP expired. Please request a new one."
                if ajax:
                    return JsonResponse({"ok": False, "error": error})
                messages.error(request, error)
                return render(request, "accounts/login.html", {"otp_phone": otp_phone})

            if entered != request.session.get(OTP_SESSION_CODE):
                error = "Incorrect OTP. Please try again."
                if ajax:
                    return JsonResponse({"ok": False, "error": error})
                messages.error(request, error)
                return render(request, "accounts/login.html", {"otp_phone": otp_phone})

            user, created = User.objects.get_or_create(
                phone=otp_phone,
                defaults={
                    "username": f"cust_{otp_phone}",
                    "role": User.Role.CUSTOMER,
                },
            )
            if created:
                user.set_unusable_password()
                user.save()

            for key in (OTP_SESSION_PHONE, OTP_SESSION_CODE, OTP_SESSION_EXPIRES):
                request.session.pop(key, None)

            auth_login(request, user)
            welcome = (
                "Welcome to MeatBox!" if created else f"Welcome back, {user.first_name or user.username}!"
            )
            next_url = request.GET.get("next") or request.POST.get("next")

            if ajax:
                return JsonResponse(
                    {
                        "ok": True,
                        "authenticated": True,
                        "message": welcome,
                        "redirect": next_url or reverse(dashboard_url_for_role(user.role)),
                    }
                )

            messages.success(request, welcome)
            return redirect(next_url or reverse(dashboard_url_for_role(user.role)))

    return render(request, "accounts/login.html", {"otp_phone": otp_phone})


@login_required
def dashboard_redirect(request):
    """Generic '/dashboard/' entry point: bounce to the correct
    role-specific dashboard. Never renders anything itself."""
    return redirect(reverse(dashboard_url_for_role(request.user.role)))


@role_required(User.Role.BRANCH_MANAGER)
def manager_dashboard(request):
    from store.models import Notification

    # Show any "Delivered" (or other) notices queued for this manager
    # since their last visit, then mark them read so they don't repeat.
    pending_notifications = Notification.objects.filter(
        recipient=request.user, is_read=False
    )
    for note in pending_notifications:
        messages.info(request, note.message)
    pending_notifications.update(is_read=True)

    branch = request.user.branch
    orders = []
    todays_orders = pending_orders = completed_orders = 0
    delivery_people = []

    if branch is not None:
        orders = (
            branch.orders.select_related("customer", "delivery_person")
            .prefetch_related("items")
            .all()
        )
        today = timezone.localdate()
        todays_orders = orders.filter(created_at__date=today).count()
        pending_orders = orders.exclude(status="DELIVERED").count()
        completed_orders = orders.filter(status="DELIVERED").count()
        delivery_people = User.objects.filter(
            role=User.Role.DELIVERY_PERSON, branch=branch
        )

    context = {
        "manager": request.user,
        "branch": branch,
        "todays_orders": todays_orders,
        "pending_orders": pending_orders,
        "completed_orders": completed_orders,
        "recent_orders": orders[:20],
        "delivery_people": delivery_people,
    }
    return render(request, "accounts/manager_dashboard.html", context)


@role_required(User.Role.BRANCH_MANAGER)
@require_POST
def assign_delivery_person(request, order_id):
    """Lets a branch manager (re)assign, or manually assign, a delivery
    person to one of their branch's orders."""
    from store.models import Order

    order = get_object_or_404(Order, id=order_id, branch=request.user.branch)
    delivery_person_id = request.POST.get("delivery_person_id")
    delivery_person = get_object_or_404(
        User, id=delivery_person_id, role=User.Role.DELIVERY_PERSON, branch=order.branch
    )
    order.delivery_person = delivery_person
    order.status = Order.Status.ASSIGNED
    order.assigned_at = timezone.now()
    order.save(update_fields=["delivery_person", "status", "assigned_at"])
    messages.success(request, f"Order #{order.id} assigned to {delivery_person}.")
    return redirect(reverse("manager_dashboard"))


@role_required(User.Role.DELIVERY_PERSON)
def delivery_dashboard(request):
    """Delivery person's list of orders assigned to them, with a way to
    mark each one Delivered once it's handed to the customer."""
    orders = (
        request.user.deliveries.select_related("customer", "branch")
        .prefetch_related("items")
        .all()
    )
    context = {
        "rider": request.user,
        "branch": request.user.branch,
        "active_orders": orders.exclude(status="DELIVERED"),
        "delivered_orders": orders.filter(status="DELIVERED")[:20],
    }
    return render(request, "accounts/delivery_dashboard.html", context)


@role_required(User.Role.DELIVERY_PERSON)
@require_POST
def mark_delivered(request, order_id):
    from store.models import Notification, Order

    order = get_object_or_404(Order, id=order_id, delivery_person=request.user)
    order.status = Order.Status.DELIVERED
    order.delivered_at = timezone.now()
    order.save(update_fields=["status", "delivered_at"])
    messages.success(request, f"Order #{order.id} marked as delivered.")

    # The customer and their branch manager are on different sessions,
    # so they can't be reached with the request-scoped `messages` above —
    # queue each of them a Notification to show as a "Delivered" message
    # the next time they load a page.
    Notification.objects.create(
        recipient=order.customer,
        order=order,
        message=f"Your order #{order.id} has been delivered. Enjoy!",
    )
    for manager in User.objects.filter(
        role=User.Role.BRANCH_MANAGER, branch=order.branch
    ):
        Notification.objects.create(
            recipient=manager,
            order=order,
            message=(
                f"Order #{order.id} for "
                f"{order.customer.get_full_name() or order.customer.username} "
                "has been delivered."
            ),
        )

    return redirect(reverse("delivery_dashboard"))


@role_required(User.Role.SUPER_ADMIN)
def admin_dashboard(request):
    from store.models import Order

    context = {
        "admin": request.user,
        "total_customers": UserModel.objects.filter(role=User.Role.CUSTOMER).count(),
        "total_branches": Branch.objects.count(),
        "total_branch_managers": UserModel.objects.filter(
            role=User.Role.BRANCH_MANAGER
        ).count(),
        "total_orders": Order.objects.count(),
        "branches": Branch.objects.all(),
    }
    return render(request, "accounts/admin_dashboard.html", context)


@login_required
def profile(request):
    if request.method == "POST":
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated.")
            return redirect(reverse("profile"))
    else:
        form = ProfileForm(instance=request.user)
    return render(request, "accounts/profile.html", {"form": form})

from django.contrib import messages
from django.contrib.auth import authenticate, get_user_model, login as auth_login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .decorators import dashboard_url_for_role, role_required
from .forms import CustomerLoginForm, CustomerRegisterForm, ProfileForm
from .models import Branch, User

UserModel = get_user_model()


def _safe_next_url(request, candidate):
    """Only follow `?next=` / posted `next` if it's a real, local, non-empty
    path — never a bare string like the literal "None" that shows up when
    a template renders an unset `next` context variable."""
    if not candidate:
        return None
    if not url_has_allowed_host_and_scheme(
        candidate, allowed_hosts={request.get_host()}, require_https=request.is_secure()
    ):
        return None
    return candidate


class RoleAwareLoginView(LoginView):
    """Staff (Branch Manager / Delivery Person / Super Admin) sign-in.
    Deliberately not linked from the public storefront — customers use
    the phone/password flow at /login/ instead."""

    template_name = "accounts/staff_login.html"
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse(dashboard_url_for_role(self.request.user.role))


def customer_login(request):
    """
    Sign-in page for existing customers: phone number + password.

    New customers are no longer created here — they must first sign up
    on the separate /register/ page (see `customer_register` below).
    """
    if request.user.is_authenticated:
        return redirect(reverse(dashboard_url_for_role(request.user.role)))

    next_url = _safe_next_url(request, request.GET.get("next") or request.POST.get("next"))
    form = CustomerLoginForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        phone = form.cleaned_data["phone"]
        password = form.cleaned_data["password"]

        user_obj = User.objects.filter(phone=phone, role=User.Role.CUSTOMER).first()
        if user_obj is None:
            form.add_error(None, "No account found with that phone number.")
        else:
            user = authenticate(request, username=user_obj.username, password=password)
            if user is None:
                form.add_error(None, "Incorrect password. Please try again.")
            else:
                auth_login(request, user)
                messages.success(request, f"Welcome back, {user.first_name or user.username}!")
                return redirect(next_url or reverse(dashboard_url_for_role(user.role)))

    return render(request, "accounts/login.html", {"form": form, "next": next_url or ""})


def customer_register(request):
    """
    Sign-up page for new customers, kept on its own page (separate from
    /login/): full name, phone number, email address and password.
    """
    if request.user.is_authenticated:
        return redirect(reverse(dashboard_url_for_role(request.user.role)))

    next_url = _safe_next_url(request, request.GET.get("next") or request.POST.get("next"))
    form = CustomerRegisterForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        full_name = form.cleaned_data["full_name"]
        name_parts = full_name.split(None, 1)
        first_name = name_parts[0]
        last_name = name_parts[1] if len(name_parts) > 1 else ""
        phone = form.cleaned_data["phone"]
        email = form.cleaned_data["email"]
        password = form.cleaned_data["password"]

        user = User(
            username=f"cust_{phone}",
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            role=User.Role.CUSTOMER,
        )
        user.set_password(password)
        user.save()

        auth_login(request, user)
        messages.success(request, f"Welcome to MeatBox, {first_name}!")
        return redirect(next_url or reverse(dashboard_url_for_role(user.role)))

    return render(request, "accounts/register.html", {"form": form, "next": next_url or ""})


@login_required
def dashboard_redirect(request):
    """Generic '/dashboard/' entry point: bounce to the correct
    role-specific dashboard. Never renders anything itself."""
    return redirect(reverse(dashboard_url_for_role(request.user.role)))


@role_required(User.Role.BRANCH_MANAGER)
def manager_dashboard(request):
    # "Delivered" (and other) notices for this manager now live in the
    # notification bell in the topbar instead of a one-time flash
    # message — see store.context_processors.notifications.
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

    recent_orders = (
        Order.objects.select_related("customer", "branch", "delivery_person")
        .prefetch_related("items")
        .all()[:30]
    )

    context = {
        "admin": request.user,
        "total_customers": UserModel.objects.filter(role=User.Role.CUSTOMER).count(),
        "total_branches": Branch.objects.count(),
        "total_branch_managers": UserModel.objects.filter(
            role=User.Role.BRANCH_MANAGER
        ).count(),
        "total_orders": Order.objects.count(),
        "branches": Branch.objects.all(),
        "recent_orders": recent_orders,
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

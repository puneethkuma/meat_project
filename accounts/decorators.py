from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.urls import reverse


def dashboard_url_for_role(role):
    """Single source of truth mapping a role to where signing in sends
    them. Customers have no dashboard at all — they sign in purely to
    shop, so they're sent straight back to the storefront. Staff roles
    (Branch Manager / Delivery Person / Super Admin) still get their
    internal dashboards."""
    from .models import User

    return {
        User.Role.CUSTOMER: "store:index",
        User.Role.BRANCH_MANAGER: "manager_dashboard",
        User.Role.DELIVERY_PERSON: "delivery_dashboard",
        User.Role.SUPER_ADMIN: "admin_dashboard",
    }.get(role, "login")


def role_required(*roles):
    """
    Restrict a view to users whose `role` is in `roles`.

    - Anonymous users are sent to log in. Staff-only views (Branch
      Manager / Delivery Person / Super Admin) send them to the
      un-advertised staff login; customer views send them to the
      customer phone/password sign-in.
    - Authenticated users with the wrong role are bounced back to their
      OWN dashboard with a message, instead of ever rendering the
      requested page. This is what stops, e.g., a Customer from viewing
      the Super Admin dashboard just by typing its URL.
    """
    from .models import User

    staff_roles = {User.Role.BRANCH_MANAGER, User.Role.DELIVERY_PERSON, User.Role.SUPER_ADMIN}
    login_url = "staff_login" if set(roles) and set(roles) <= staff_roles else "login"

    def decorator(view_func):
        @wraps(view_func)
        @login_required(login_url=login_url)
        def _wrapped_view(request, *args, **kwargs):
            if request.user.role not in roles:
                messages.error(
                    request, "You don't have permission to access that page."
                )
                return redirect(reverse(dashboard_url_for_role(request.user.role)))
            return view_func(request, *args, **kwargs)

        return _wrapped_view

    return decorator

from django.contrib.auth.views import LogoutView
from django.urls import path

from . import views

urlpatterns = [
    # Customer-facing sign in (mobile number + password) and sign up.
    path("login/", views.customer_login, name="login"),
    path("register/", views.customer_register, name="register"),
    # Staff sign-in — not linked anywhere on the public storefront.
    path("staff/login/", views.RoleAwareLoginView.as_view(), name="staff_login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("profile/", views.profile, name="profile"),
    path("dashboard/", views.dashboard_redirect, name="dashboard"),
    path("dashboard/manager/", views.manager_dashboard, name="manager_dashboard"),
    path(
        "dashboard/manager/orders/<int:order_id>/assign/",
        views.assign_delivery_person,
        name="assign_delivery_person",
    ),
    path("dashboard/delivery/", views.delivery_dashboard, name="delivery_dashboard"),
    path(
        "dashboard/delivery/orders/<int:order_id>/deliver/",
        views.mark_delivered,
        name="mark_delivered",
    ),
    path("dashboard/admin/", views.admin_dashboard, name="admin_dashboard"),
]

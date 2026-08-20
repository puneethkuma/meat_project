from django.urls import path

from . import product_views, views

app_name = "store"

urlpatterns = [
    path("", views.index, name="index"),
    path("checkout/", views.checkout, name="checkout"),
    # ---- PhonePe payment gateway ----
    path("pay/<int:order_id>/", views.pay_with_phonepe, name="pay"),
    path("payment-return/<int:order_id>/", views.phonepe_payment_return, name="payment_return"),
    path("payment-failed/<int:order_id>/", views.payment_failed, name="payment_failed"),
    # ---- Product catalogue management (Branch Manager + Super Admin) ----
    path("dashboard/products/", product_views.product_list, name="product_list"),
    path("dashboard/products/add/", product_views.product_create, name="product_create"),
    path("dashboard/products/<str:product_id>/edit/", product_views.product_edit, name="product_edit"),
    path(
        "dashboard/products/<str:product_id>/toggle/",
        product_views.product_toggle_active,
        name="product_toggle_active",
    ),
    path(
        "dashboard/products/<str:product_id>/delete/",
        product_views.product_delete,
        name="product_delete",
    ),
]

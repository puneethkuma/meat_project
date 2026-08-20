from django.urls import path

from . import views

app_name = "store"

urlpatterns = [
    path("", views.index, name="index"),
    path("checkout/", views.checkout, name="checkout"),
    path("pay/<int:order_id>/", views.pay, name="pay"),
    path("payment-return/<int:order_id>/", views.payment_return, name="payment_return"),
    path("my-orders/", views.my_orders, name="my_orders"),
    path("notifications/", views.notifications_list, name="notifications_list"),
    path(
        "notifications/mark-read/",
        views.notifications_mark_read,
        name="notifications_mark_read",
    ),
]

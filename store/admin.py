from django.contrib import admin

from .models import Notification, Order, OrderItem, Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "category", "price", "was_price", "is_active")
    list_filter = ("category", "is_active")
    search_fields = ("id", "name")


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "product_name", "unit_price", "quantity", "line_total")
    can_delete = False


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "customer",
        "branch",
        "delivery_person",
        "status",
        "total_amount",
        "payment_method",
        "payment_status",
        "transaction_id",
        "created_at",
    )
    list_filter = ("status", "branch", "payment_method", "payment_status")
    search_fields = ("id", "customer__username", "delivery_address", "transaction_id", "payment_reference")
    readonly_fields = ("transaction_id", "paid_at")
    inlines = [OrderItemInline]


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ("id", "recipient", "order", "message", "is_read", "created_at")
    list_filter = ("is_read",)
    search_fields = ("recipient__username", "message")

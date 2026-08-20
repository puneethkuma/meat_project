from django.contrib import admin
from django.utils.html import format_html

from .forms import generate_product_id
from .models import Notification, Order, OrderItem, Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Admin catalogue management — mirrors the Branch Manager / Super
    Admin dashboard (photo, price, description, category, branch scope)
    so a Super Admin can manage products from either place with the
    same result: same auto-generated id, same "created_by" tracking."""

    # ---- List page ------------------------------------------------
    list_display = (
        "thumbnail",
        "name",
        "category",
        "price_display",
        "branch_display",
        "status_badge",
        "created_by",
        "created_at",
    )
    list_display_links = ("thumbnail", "name")
    list_editable = ()
    list_filter = ("category", "is_active", "branch")
    search_fields = ("id", "name", "description", "meta")
    ordering = ("category", "name")
    list_per_page = 25
    date_hierarchy = "created_at"
    actions = ("mark_active", "mark_inactive")

    # ---- Detail / add page -----------------------------------------
    readonly_fields = ("id", "photo_preview", "created_by", "created_at", "updated_at")
    autocomplete_fields = ("branch",)
    fieldsets = (
        ("Product details", {
            "fields": ("name", "category", "description", "meta"),
            "description": "The name, category and description are what customers see on the storefront.",
        }),
        ("Photo", {
            "fields": ("photo", "photo_preview"),
        }),
        ("Pricing", {
            "fields": ("price", "was_price"),
            "description": "Set “Original price” only if this item is on discount — it's shown struck through next to the current price.",
        }),
        ("Availability & branch scope", {
            "fields": ("is_active", "branch"),
            "description": "Leave branch empty to publish this product at every outlet.",
        }),
        ("Record info", {
            "fields": ("id", "created_by", "created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )

    # ---- Presentation helpers ---------------------------------------
    @admin.display(description="Photo")
    def thumbnail(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" style="width:48px;height:48px;object-fit:cover;'
                'border-radius:8px;border:1px solid #e2e2e2;" />',
                obj.photo.url,
            )
        return format_html(
            '<div style="width:48px;height:48px;border-radius:8px;background:#f1f1f1;'
            'display:flex;align-items:center;justify-content:center;font-size:18px;'
            'color:#bbb;">{}</div>',
            "🍖",
        )

    @admin.display(description="Preview")
    def photo_preview(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" style="max-width:260px;max-height:260px;object-fit:cover;'
                'border-radius:12px;border:1px solid #e2e2e2;box-shadow:0 1px 4px rgba(0,0,0,.08);" />',
                obj.photo.url,
            )
        return format_html('<span style="color:#999;">{}</span>', "No photo uploaded yet.")

    @admin.display(description="Price", ordering="price")
    def price_display(self, obj):
        if obj.was_price:
            return format_html(
                '<span style="font-weight:600;color:#1a7a3c;">₹{}</span> '
                '<span style="color:#999;text-decoration:line-through;font-size:12px;">₹{}</span>',
                obj.price, obj.was_price,
            )
        return format_html('<span style="font-weight:600;">₹{}</span>', obj.price)

    @admin.display(description="Branch")
    def branch_display(self, obj):
        return obj.branch.name if obj.branch_id else "All branches"

    @admin.display(description="Status", ordering="is_active")
    def status_badge(self, obj):
        if obj.is_active:
            return format_html(
                '<span style="background:#e6f6ea;color:#1a7a3c;padding:3px 10px;'
                'border-radius:999px;font-size:12px;font-weight:600;">{}</span>',
                "Live",
            )
        return format_html(
            '<span style="background:#fdeceb;color:#c0392b;padding:3px 10px;'
            'border-radius:999px;font-size:12px;font-weight:600;">{}</span>',
            "Hidden",
        )

    # ---- Behaviour ----------------------------------------------------
    def save_model(self, request, obj, form, change):
        # Same auto-id scheme the manager dashboard uses, so products
        # added here slot into the catalogue with the same style of id
        # (e.g. "chi-boneless-thigh-4f2a") instead of needing one typed
        # in by hand.
        if not change and not obj.id:
            obj.id = generate_product_id(obj.name, obj.category)
        if not obj.created_by_id:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)

    # ---- Bulk actions ---------------------------------------------------
    @admin.action(description="Mark selected products as active (Live)")
    def mark_active(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f"{updated} product(s) marked Live.")

    @admin.action(description="Mark selected products as inactive (Hidden)")
    def mark_inactive(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f"{updated} product(s) marked Hidden.")

    class Media:
        css = {"all": ("store/admin_product.css",)}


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

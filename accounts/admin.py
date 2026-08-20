from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import Branch, ServiceArea, User


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    """Extends Django's built-in UserAdmin so Super Admin can manage
    roles and branch assignments from one familiar screen."""

    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "role",
        "branch",
        "is_active",
    )
    list_filter = ("role", "branch", "is_active", "is_staff")
    search_fields = ("username", "first_name", "last_name", "email")

    fieldsets = DjangoUserAdmin.fieldsets + (
        ("MeatBox Role & Branch", {"fields": ("role", "branch", "phone")}),
    )
    add_fieldsets = DjangoUserAdmin.add_fieldsets + (
        ("MeatBox Role & Branch", {"fields": ("role", "branch", "phone")}),
    )


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "phone", "is_active", "created_at")
    list_filter = ("is_active", "city")
    search_fields = ("name", "city", "address")


@admin.register(ServiceArea)
class ServiceAreaAdmin(admin.ModelAdmin):
    """Lets Super Admin edit the demo pincode/area -> branch map without
    touching code: add, remove, or re-point any row here."""

    list_display = ("pincode", "area_name", "branch", "is_active")
    list_filter = ("branch", "is_active")
    search_fields = ("pincode", "area_name")

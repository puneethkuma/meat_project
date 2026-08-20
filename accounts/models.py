import re

from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models

from .managers import UserManager

# Matches a 6-digit Indian pincode anywhere inside a longer string (e.g.
# a full delivery address the customer typed).
PINCODE_RE = re.compile(r"\d{6}")


class Branch(models.Model):
    """
    A physical MeatBox branch/outlet.

    Only "Yeshwanthpur Branch" exists today, but nothing here is hard-coded
    to that branch: Super Admin can add more branches later from Django
    Admin (or a future UI) with zero code changes.
    """

    name = models.CharField(max_length=150, unique=True)
    address = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100, blank=True, default="Bengaluru")
    phone = models.CharField(max_length=20, blank=True)
    is_active = models.BooleanField(
        default=True,
        help_text="Inactive branches are hidden from new assignments but keep their history.",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Branch"
        verbose_name_plural = "Branches"

    def __str__(self):
        return self.name


class ServiceArea(models.Model):
    """
    Demo-only `pincode/area -> nearest branch` mapping.

    This is a deliberately simple database lookup table used instead of
    Google Maps / GPS / any distance API: at checkout the customer's
    delivery pincode (or area name) is matched against these rows to
    decide which Branch fulfils the order. Super Admin can add, remove,
    or re-map areas any time from Django Admin with zero code changes.
    """

    pincode = models.CharField(
        max_length=10,
        unique=True,
        help_text="6-digit Bengaluru pincode, e.g. 560022.",
    )
    area_name = models.CharField(
        max_length=100,
        help_text="Human-readable locality name, e.g. 'Malleshwaram'.",
    )
    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        related_name="service_areas",
        help_text="The branch that delivers to this pincode/area.",
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["pincode"]
        verbose_name = "Service Area"
        verbose_name_plural = "Service Areas"

    def __str__(self):
        return f"{self.pincode} ({self.area_name}) → {self.branch.name}"


def resolve_branch_for_location(*location_texts):
    """
    Backend-only branch routing for checkout.

    Given one or more free-text strings the customer entered (delivery
    pincode/area field, and/or their full address as a fallback), find
    the Branch responsible for that location using the ServiceArea
    table. Never trusts a branch chosen client-side.

    Lookup order:
      1. Any 6-digit pincode found in the text, matched exactly against
         ServiceArea.pincode.
      2. A known area name found as a substring of the text (case
         insensitive) — lets "Malleshwaram" or a full address that
         mentions it resolve correctly even without a pincode.

    Returns the matching (active) Branch, or None if nothing matches.
    """
    texts = [t for t in location_texts if t]
    if not texts:
        return None

    areas = (
        ServiceArea.objects.filter(is_active=True, branch__is_active=True)
        .select_related("branch")
    )

    # Pass 1: exact pincode match.
    for text in texts:
        for pincode in PINCODE_RE.findall(text):
            area = areas.filter(pincode=pincode).first()
            if area:
                return area.branch

    # Pass 2: area-name substring match.
    areas_by_name = list(areas)
    for text in texts:
        lowered = text.lower()
        for area in areas_by_name:
            if area.area_name.lower() in lowered:
                return area.branch

    return None


class User(AbstractUser):
    """
    MeatBox's single custom user model. A `role` field drives which
    dashboard a user lands on and what they're allowed to see.

    Roles:
      - CUSTOMER: shops on the site, sees only the Customer Dashboard.
      - BRANCH_MANAGER: manages exactly one Branch (see `branch` below).
      - SUPER_ADMIN: full access across every branch.
    """

    class Role(models.TextChoices):
        CUSTOMER = "CUSTOMER", "Customer"
        BRANCH_MANAGER = "BRANCH_MANAGER", "Branch Manager"
        DELIVERY_PERSON = "DELIVERY_PERSON", "Delivery Person"
        SUPER_ADMIN = "SUPER_ADMIN", "Super Admin"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CUSTOMER,
        help_text="Controls which dashboard this user is routed to.",
    )
    branch = models.ForeignKey(
        Branch,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="managers",
        help_text="Required for Branch Manager / Delivery Person. Not used for Customer / Super Admin.",
    )
    phone = models.CharField(
        max_length=15, blank=True, null=True, unique=True, default=None
    )

    objects = UserManager()

    BRANCH_REQUIRED_ROLES = (Role.BRANCH_MANAGER, Role.DELIVERY_PERSON)

    def clean(self):
        super().clean()
        if self.role in self.BRANCH_REQUIRED_ROLES and self.branch_id is None:
            raise ValidationError(
                {"branch": "A Branch Manager or Delivery Person must be assigned to a branch."}
            )
        if self.role not in self.BRANCH_REQUIRED_ROLES and self.branch_id is not None:
            raise ValidationError(
                {"branch": "Only Branch Managers and Delivery Persons can be assigned to a branch."}
            )

    def save(self, *args, **kwargs):
        # Super Admins always need Django Admin access; keep this in sync
        # regardless of how the account was created (admin, shell, command).
        if self.role == self.Role.SUPER_ADMIN:
            self.is_staff = True
            self.is_superuser = True
        super().save(*args, **kwargs)

    @property
    def is_customer(self):
        return self.role == self.Role.CUSTOMER

    @property
    def is_branch_manager(self):
        return self.role == self.Role.BRANCH_MANAGER

    @property
    def is_delivery_person(self):
        return self.role == self.Role.DELIVERY_PERSON

    @property
    def is_super_admin(self):
        return self.role == self.Role.SUPER_ADMIN

    def __str__(self):
        return self.get_full_name() or self.username

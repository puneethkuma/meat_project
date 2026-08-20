from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models

from .managers import UserManager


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

from django.conf import settings
from django.db import models

from accounts.models import Branch


class Product(models.Model):
    """
    A sellable MeatBox item (chicken / mutton / seafood cut).

    The id matches the ids already used in the storefront's product
    catalogue (store/static/store/script.js) so the cart the customer
    builds in the browser maps 1:1 onto real rows here at checkout.
    """

    id = models.CharField(max_length=20, primary_key=True)
    category = models.CharField(max_length=20)
    name = models.CharField(max_length=150)
    meta = models.CharField(max_length=150, blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    was_price = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    icon = models.CharField(max_length=50, blank=True)
    tag = models.CharField(max_length=50, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["category", "name"]

    def __str__(self):
        return self.name


class Order(models.Model):
    """A customer's order, routed to a single branch and (once assigned)
    handled by one delivery person."""

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        ASSIGNED = "ASSIGNED", "Assigned to Delivery Person"
        DELIVERED = "DELIVERED", "Delivered"

    class PaymentMethod(models.TextChoices):
        PHONEPE = "PHONEPE", "PhonePe"
        COD = "COD", "Cash on Delivery"

    class PaymentStatus(models.TextChoices):
        PENDING = "PENDING", "Pending"
        PAID = "PAID", "Paid"
        FAILED = "FAILED", "Failed"

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="orders",
    )
    branch = models.ForeignKey(
        Branch,
        on_delete=models.PROTECT,
        related_name="orders",
    )
    delivery_person = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="deliveries",
        limit_choices_to={"role": "DELIVERY_PERSON"},
    )
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PENDING
    )
    delivery_address = models.CharField(max_length=255)
    contact_phone = models.CharField(max_length=20)
    total_amount = models.DecimalField(max_digits=9, decimal_places=2, default=0)

    # ---- Payment ----
    payment_method = models.CharField(
        max_length=20, choices=PaymentMethod.choices, default=PaymentMethod.COD
    )
    payment_status = models.CharField(
        max_length=20, choices=PaymentStatus.choices, default=PaymentStatus.PENDING
    )
    # Reserved for any gateway-side reference we may want to store.
    # Blank for Cash on Delivery.
    payment_reference = models.CharField(max_length=100, blank=True)
    # PhonePe's transaction/order id, filled in once payment is confirmed.
    transaction_id = models.CharField(max_length=40, blank=True)
    paid_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    assigned_at = models.DateTimeField(null=True, blank=True)
    delivered_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Order #{self.id} — {self.customer} — {self.branch}"

    def recalculate_total(self):
        total = sum(item.line_total for item in self.items.all())
        self.total_amount = total
        return total


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(
        Product, on_delete=models.SET_NULL, null=True, related_name="order_items"
    )
    # Snapshots so historical orders stay accurate even if a Product's
    # name/price changes later.
    product_name = models.CharField(max_length=150)
    unit_price = models.DecimalField(max_digits=8, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    @property
    def line_total(self):
        return self.unit_price * self.quantity

    def __str__(self):
        return f"{self.quantity} x {self.product_name}"


class Notification(models.Model):
    """A short message queued for a user to see on their next page
    load — used to tell a customer and the branch manager that an
    order has been delivered, since they're on a different session
    to the delivery person who marks it, so Django's request-scoped
    `messages` framework can't reach them directly."""

    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications",
    )
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="notifications",
        null=True,
        blank=True,
    )
    message = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"To {self.recipient}: {self.message}"

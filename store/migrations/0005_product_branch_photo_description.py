import django.db.models.deletion
import django.utils.timezone
from django.conf import settings
from django.db import migrations, models

import store.models


class Migration(migrations.Migration):

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ("accounts", "0001_initial"),
        ("store", "0004_order_payment_fields"),
    ]

    operations = [
        migrations.AddField(
            model_name="product",
            name="branch",
            field=models.ForeignKey(
                blank=True,
                help_text="Leave blank (Super Admin only) to make this product available at every branch.",
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name="products",
                to="accounts.branch",
            ),
        ),
        migrations.AddField(
            model_name="product",
            name="created_by",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="products_added",
                to=settings.AUTH_USER_MODEL,
            ),
        ),
        migrations.AddField(
            model_name="product",
            name="created_at",
            field=models.DateTimeField(
                auto_now_add=True, default=django.utils.timezone.now
            ),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="product",
            name="updated_at",
            field=models.DateTimeField(auto_now=True),
        ),
        migrations.AddField(
            model_name="product",
            name="description",
            field=models.TextField(
                blank=True,
                help_text="Full description shown to customers — cut, weight, freshness notes, etc.",
            ),
        ),
        migrations.AddField(
            model_name="product",
            name="photo",
            field=models.ImageField(
                blank=True,
                help_text="Product photo shown on the storefront and in the catalogue.",
                null=True,
                upload_to=store.models.product_photo_path,
            ),
        ),
        migrations.AlterField(
            model_name="product",
            name="meta",
            field=models.CharField(
                blank=True,
                help_text="Short line under the name, e.g. 'Bone-in · 500g'.",
                max_length=150,
            ),
        ),
        migrations.AlterField(
            model_name="product",
            name="category",
            field=models.CharField(
                choices=[
                    ("chicken", "Chicken"),
                    ("mutton", "Mutton"),
                    ("seafood", "Seafood"),
                    ("eggs", "Eggs & Dairy"),
                    ("other", "Other"),
                ],
                default="chicken",
                max_length=20,
            ),
        ),
    ]

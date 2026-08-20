from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ("accounts", "0005_alter_user_phone_unique"),
    ]

    operations = [
        migrations.CreateModel(
            name="ServiceArea",
            fields=[
                (
                    "id",
                    models.AutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                (
                    "pincode",
                    models.CharField(
                        help_text="6-digit Bengaluru pincode, e.g. 560022.",
                        max_length=10,
                        unique=True,
                    ),
                ),
                (
                    "area_name",
                    models.CharField(
                        help_text="Human-readable locality name, e.g. 'Malleshwaram'.",
                        max_length=100,
                    ),
                ),
                ("is_active", models.BooleanField(default=True)),
                (
                    "branch",
                    models.ForeignKey(
                        help_text="The branch that delivers to this pincode/area.",
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="service_areas",
                        to="accounts.branch",
                    ),
                ),
            ],
            options={
                "verbose_name": "Service Area",
                "verbose_name_plural": "Service Areas",
                "ordering": ["pincode"],
            },
        ),
    ]

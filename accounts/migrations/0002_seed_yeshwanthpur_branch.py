from django.db import migrations


def create_branch(apps, schema_editor):
    Branch = apps.get_model("accounts", "Branch")
    Branch.objects.get_or_create(
        name="Yeshwanthpur Branch",
        defaults={"city": "Bengaluru"},
    )


def remove_branch(apps, schema_editor):
    Branch = apps.get_model("accounts", "Branch")
    Branch.objects.filter(name="Yeshwanthpur Branch").delete()


class Migration(migrations.Migration):

    dependencies = [
        ("accounts", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_branch, remove_branch),
    ]

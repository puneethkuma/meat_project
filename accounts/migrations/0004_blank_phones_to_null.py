from django.db import migrations


def blank_phones_to_null(apps, schema_editor):
    User = apps.get_model("accounts", "User")
    User.objects.filter(phone="").update(phone=None)


def noop_reverse(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ("accounts", "0003_alter_user_branch_alter_user_role"),
    ]

    operations = [
        migrations.RunPython(blank_phones_to_null, noop_reverse),
    ]

from django.db import migrations

# Demo-only `pincode/area -> branch` map. Edit this dict (or manage
# ServiceArea rows from Django Admin later) to change routing — no other
# code needs to change.
BRANCH_SERVICE_AREAS = {
    "Yeshwanthpur Branch": {
        "city": "Bengaluru",
        "areas": [
            ("560022", "Yeshwanthpur"),
            ("560054", "New BEL Road"),
            ("560003", "Malleshwaram"),
        ],
    },
    "Vidhyaranyapura Branch": {
        "city": "Bengaluru",
        "areas": [
            ("560097", "Vidhyaranyapura"),
            ("560013", "Jalahalli"),
            ("560064", "Yelahanka"),
        ],
    },
    "Hebbal Branch": {
        "city": "Bengaluru",
        "areas": [
            ("560024", "Hebbal"),
            ("560094", "Sanjaynagar"),
            ("560045", "Nagawara"),
        ],
    },
}


def seed_branches_and_areas(apps, schema_editor):
    Branch = apps.get_model("accounts", "Branch")
    ServiceArea = apps.get_model("accounts", "ServiceArea")

    for branch_name, info in BRANCH_SERVICE_AREAS.items():
        branch, _ = Branch.objects.get_or_create(
            name=branch_name, defaults={"city": info["city"]}
        )
        for pincode, area_name in info["areas"]:
            ServiceArea.objects.get_or_create(
                pincode=pincode,
                defaults={"area_name": area_name, "branch": branch},
            )


def remove_branches_and_areas(apps, schema_editor):
    Branch = apps.get_model("accounts", "Branch")
    ServiceArea = apps.get_model("accounts", "ServiceArea")

    all_pincodes = [
        pincode
        for info in BRANCH_SERVICE_AREAS.values()
        for pincode, _ in info["areas"]
    ]
    ServiceArea.objects.filter(pincode__in=all_pincodes).delete()
    # Only remove the two branches this migration added; Yeshwanthpur
    # Branch pre-dates this migration and is owned by an earlier one.
    Branch.objects.filter(
        name__in=["Vidhyaranyapura Branch", "Hebbal Branch"]
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("accounts", "0006_servicearea"),
    ]

    operations = [
        migrations.RunPython(seed_branches_and_areas, remove_branches_and_areas),
    ]

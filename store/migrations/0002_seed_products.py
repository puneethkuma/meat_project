from django.db import migrations

PRODUCTS = [
    # Chicken
    dict(id='c1', category='chicken', name='Chicken Curry Cut', meta='Bone-in · 500g', price=239, was_price=279, icon='curry_chicken', tag='Bestseller'),
    dict(id='c2', category='chicken', name='Boneless Chicken Breast', meta='Skinless · 450g', price=319, was_price=349, icon='breast', tag='High Protein'),
    dict(id='c3', category='chicken', name='Chicken Drumsticks', meta='8 pcs · 500g', price=229, was_price=249, icon='drumstick', tag="Kids' Favourite"),
    dict(id='c4', category='chicken', name='Chicken Wings', meta='12 pcs · 450g', price=199, was_price=219, icon='wing', tag='Party Pack'),
    dict(id='c5', category='chicken', name='Chicken Keema (Mince)', meta='Ground · 500g', price=259, was_price=279, icon='mince', tag='Fresh Ground'),
    dict(id='c6', category='chicken', name='Whole Chicken, Skinless', meta='Cleaned · 1kg', price=279, was_price=309, icon='wholebird', tag='Family Pack'),
    dict(id='c7', category='chicken', name='Chicken Lollipop', meta='10 pcs · 400g', price=249, was_price=269, icon='drumstick', tag='Ready To Fry'),
    dict(id='c8', category='chicken', name='Boneless Chicken Cubes', meta='Curry-ready · 500g', price=329, was_price=359, icon='breast', tag='Trending'),
    # Mutton
    dict(id='m1', category='mutton', name='Mutton Curry Cut', meta='Bone-in · 500g', price=549, was_price=599, icon='mutton_curry', tag='Bestseller'),
    dict(id='m2', category='mutton', name='Boneless Mutton Cubes', meta='Curry-ready · 500g', price=629, was_price=669, icon='mutton_curry', tag='Premium'),
    dict(id='m3', category='mutton', name='Mutton Chops', meta='8 pcs · 500g', price=589, was_price=629, icon='chops', tag='Grill Special'),
    dict(id='m4', category='mutton', name='Mutton Liver', meta='Cleaned · 400g', price=329, was_price=359, icon='liver', tag='Iron Rich'),
    dict(id='m5', category='mutton', name='Mutton Keema (Mince)', meta='Ground · 500g', price=569, was_price=609, icon='mutton_mince', tag='Fresh Ground'),
    dict(id='m6', category='mutton', name='Mutton Ribs', meta='Bone-in · 500g', price=559, was_price=599, icon='chops', tag='Slow Cook'),
    # Seafood
    dict(id='s1', category='seafood', name='Tiger Prawns', meta='Deveined · 400g', price=449, was_price=499, icon='prawn', tag='Bestseller'),
    dict(id='s2', category='seafood', name='Pomfret, Whole Cleaned', meta='2 pcs · 500g', price=479, was_price=519, icon='pomfret', tag='Coastal Pick'),
    dict(id='s3', category='seafood', name='Rohu Curry Cut', meta='Bone-in · 600g', price=229, was_price=259, icon='rohu', tag='Everyday Value'),
    dict(id='s4', category='seafood', name='Basa Fish Fillet', meta='Boneless · 450g', price=339, was_price=369, icon='fillet', tag='Boneless'),
    dict(id='s5', category='seafood', name='Mud Crab', meta='Live-cleaned · 500g', price=519, was_price=559, icon='crab', tag='Limited Stock'),
    dict(id='s6', category='seafood', name='Surmai (King Fish) Steaks', meta='Sliced · 500g', price=599, was_price=649, icon='surmai', tag='Premium'),
]


def seed_products(apps, schema_editor):
    Product = apps.get_model("store", "Product")
    for data in PRODUCTS:
        Product.objects.get_or_create(id=data["id"], defaults=data)


def remove_products(apps, schema_editor):
    Product = apps.get_model("store", "Product")
    Product.objects.filter(id__in=[p["id"] for p in PRODUCTS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("store", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_products, remove_products),
    ]

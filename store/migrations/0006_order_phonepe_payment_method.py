from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0005_product_branch_photo_description'),
    ]

    operations = [
        migrations.AlterField(
            model_name='order',
            name='payment_method',
            field=models.CharField(
                choices=[('PHONEPE', 'PhonePe'), ('COD', 'Cash on Delivery')],
                default='COD',
                max_length=20,
            ),
        ),
    ]

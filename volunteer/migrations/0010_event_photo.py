from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('volunteer', '0009_itemdonation_fund'),
    ]

    operations = [
        migrations.AddField(
            model_name='event',
            name='photo',
            field=models.ImageField(blank=True, upload_to='events/'),
        ),
    ]

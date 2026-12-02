from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('volunteer', '0004_application_permission_names'),
    ]

    operations = [
        migrations.AddField(
            model_name='event',
            name='title',
            field=models.CharField(default='', max_length=120),
            preserve_default=False,
        ),
    ]

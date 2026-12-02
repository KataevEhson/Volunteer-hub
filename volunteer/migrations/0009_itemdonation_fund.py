from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('volunteer', '0008_donations'),
    ]

    operations = [
        migrations.AddField(
            model_name='itemdonation',
            name='fund',
            field=models.ForeignKey(
                blank=True, null=True, on_delete=models.SET_NULL, to='volunteer.fund',
            ),
        ),
    ]

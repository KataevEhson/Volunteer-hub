from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('volunteer', '0011_video_lesson'),
    ]

    operations = [
        migrations.AddField(
            model_name='event',
            name='address',
            field=models.CharField(default='', max_length=200),
            preserve_default=False,
        ),
    ]

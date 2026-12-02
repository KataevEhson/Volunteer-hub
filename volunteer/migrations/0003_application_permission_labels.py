from django.db import migrations


def rename_permissions(apps, schema_editor):
    permission = apps.get_model('auth', 'Permission')
    permissions = permission.objects.using(schema_editor.connection.alias).filter(
        content_type__app_label='volunteer', content_type__model='application',
    )
    permissions.filter(codename='accept_application').update(name='Принять заявку')
    permissions.filter(codename='reject_application').update(name='Отклонить заявку')


class Migration(migrations.Migration):
    dependencies = [
        ('volunteer', '0002_confirmemail'),
        ('auth', '0012_alter_user_first_name_max_length'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='application',
            options={'permissions': [
                ('accept_application', 'Принять заявку'),
                ('reject_application', 'Отклонить заявку'),
            ]},
        ),
        migrations.RunPython(rename_permissions, migrations.RunPython.noop),
    ]

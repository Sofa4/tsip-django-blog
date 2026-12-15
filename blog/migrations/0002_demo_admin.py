from django.conf import settings
from django.contrib.auth.hashers import make_password
from django.db import migrations


def create_demo_admin(apps, schema_editor):
    if not settings.DEBUG or schema_editor.connection.vendor != 'sqlite':
        return

    user_model = apps.get_model('auth', 'User')
    users = user_model.objects.using(schema_editor.connection.alias)
    if not users.exists():
        users.create(
            username='admin',
            password=make_password('admin123'),
            is_staff=True,
            is_superuser=True,
            is_active=True,
        )


class Migration(migrations.Migration):
    dependencies = [
        ('auth', '0012_alter_user_first_name_max_length'),
        ('blog', '0001_initial'),
    ]
    operations = [
        migrations.RunPython(create_demo_admin, migrations.RunPython.noop),
    ]

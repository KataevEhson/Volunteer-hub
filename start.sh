set -eu
mkdir -p /data
if [ ! -s /data/django-secret ]; then
    umask 077
    python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())' > /data/django-secret
fi
python manage.py migrate --noinput
python manage.py collectstatic --noinput
exec gunicorn core.wsgi:application --bind "0.0.0.0:${PORT:-8080}" --threads 2

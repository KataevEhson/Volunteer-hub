set -eu
export DJANGO_SETTINGS_MODULE=core.production
python manage.py migrate --noinput
python manage.py collectstatic --noinput
exec gunicorn core.wsgi:application --bind "0.0.0.0:${PORT:-8000}" --threads 2

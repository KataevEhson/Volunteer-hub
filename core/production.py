import os
from .settings import *

SECRET_KEY = os.environ.get('SECRET_KEY') or os.environ.get('DJANGO_SECRET_KEY')
if not SECRET_KEY:
    from django.core.management.utils import get_random_secret_key
    SECRET_KEY = get_random_secret_key()
DEBUG = False
ALLOWED_HOSTS = ['*']
CSRF_TRUSTED_ORIGINS = [os.environ.get('UPPCODER_SELF_URL', 'https://rj10pxwp-django-volunteer-hub.apps-2.websson.cloud')]
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True
if not os.environ.get('DATABASE_URL'):
    raise RuntimeError('Uppcoder DATABASE_URL is missing')
DATABASES = {'default': dj_database_url.parse(os.environ['DATABASE_URL'], conn_max_age=600, ssl_require=True)}
MEDIA_ROOT = Path(os.environ.get('MEDIA_ROOT', '/tmp/volunteer-media'))
STATIC_ROOT = BASE_DIR / 'staticfiles'
MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')
ROOT_URLCONF = 'core.production_urls'

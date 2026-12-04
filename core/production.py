from .settings import *

DATA_DIR = Path(os.environ.get('DATA_DIR', '/data'))
SECRET_KEY = (DATA_DIR / 'django-secret').read_text().strip()
DEBUG = False
ALLOWED_HOSTS = ['.netrun.io', 'localhost', '127.0.0.1']
CSRF_TRUSTED_ORIGINS = ['https://*.netrun.io']
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': DATA_DIR / 'volunteer.sqlite3',
    },
}
MEDIA_ROOT = DATA_DIR / 'media'
STATIC_ROOT = BASE_DIR / 'staticfiles'
MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')
ROOT_URLCONF = 'core.production_urls'

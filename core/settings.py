from pathlib import Path
import os
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / '.env')

if os.getenv('DATABASE_URL'):
    import dj_database_url


SECRET_KEY = 'django-insecure-%#%uf#w%!&p=_!x%-&3k3*3%la%kl!1lxhjuo5jxcuc)3fd2*!'




DEBUG = True

ALLOWED_HOSTS = ['*']
# Office
# python manage.py runserver 192.168.0.105:8000
# Soft club
# python manage.py runserver 192.168.0.206:8000


# My github https://github.com/KataevEhson/Volunteer-hub



INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'volunteer',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'core.urls'


TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'core.wsgi.application'


if os.getenv('DATABASE_URL'):
    DATABASES = {'default': dj_database_url.parse(os.environ['DATABASE_URL'])}
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': os.getenv('NAME'),
            'PORT':os.getenv('PORT'),
            'HOST':os.getenv('HOST'),
            'PASSWORD':os.getenv("PASSWORD"),
            'USER': os.getenv('DB_USER')
        }
    }



LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True




EMAIL_HOST_USER =os.getenv('EMAIL_HOST_USER')
EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD')

EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'

EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_TIMEOUT = 15

EMAIL_USE_TLS = True
EMAIL_USE_SSL = False




STATIC_URL = 'static/'
STATICFILES_DIRS=[BASE_DIR/ 'static']

MEDIA_URL = '/media/'

MEDIA_ROOT = BASE_DIR / 'media'


DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOGIN_URL = 'login'

LOGIN_REDIRECT_URL = 'profile'
LOGOUT_REDIRECT_URL = 'home'
DEFAULT_FROM_EMAIL = EMAIL_HOST_USER
if EMAIL_HOST_USER and '@' not in EMAIL_HOST_USER:
    DEFAULT_FROM_EMAIL = f'{EMAIL_HOST_USER}@gmail.com'

AUTH_USER_MODEL = 'volunteer.User'
if os.getenv('UPPCODER_SELF_URL'):
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
    CSRF_TRUSTED_ORIGINS = [os.environ['UPPCODER_SELF_URL']]
    ALLOWED_HOSTS = ['*']
    SECURE_SSL_REDIRECT = False

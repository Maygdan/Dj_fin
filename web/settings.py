import os
from pathlib import Path
import ssl

BASE_DIR = Path(__file__).resolve().parent.parent

AUTHENTICATION_BACKENDS = [
    'django.contrib.auth.backends.ModelBackend',
    'allauth.account.auth_backends.AuthenticationBackend',]

SECRET_KEY = 'django-insecure-j=7i9zgd9h^@e7i02xsc@hrgv7#at#mbtou+bg6au^yl5nvyac'


DEBUG = True

ALLOWED_HOSTS = ['127.0.0.1']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.sites',
    'django.contrib.flatpages',
    'work',
    'fpages',
    'django_filters',
    'accounts',  
    'allauth',
    'allauth.account',
    'allauth.socialaccount.providers.yandex',
    'django_celery_beat',
]

SITE_ID = 2

MIDDLEWARE = [
'django.middleware.security.SecurityMiddleware',
'django.contrib.sessions.middleware.SessionMiddleware',
'django.middleware.locale.LocaleMiddleware',
'django.middleware.common.CommonMiddleware',
'django.contrib.auth.middleware.AuthenticationMiddleware',
'django.contrib.messages.middleware.MessageMiddleware',
'django.middleware.clickjacking.XFrameOptionsMiddleware',
'django.contrib.flatpages.middleware.FlatpageFallbackMiddleware',
'allauth.account.middleware.AccountMiddleware',
]

ROOT_URLCONF = 'web.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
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

LOGIN_URL = 'accounts:login'
ACCOUNT_LOGIN_REDIRECT_URL = '/list/'  
ACCOUNT_LOGOUT_REDIRECT_URL = '/accounts/login/'


WSGI_APPLICATION = 'web.wsgi.application'




DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}




AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]






TIME_ZONE = 'UTC'

LANGUAGE_CODE = 'ru'
USE_I18N = True  
USE_L10N = True  

STATIC_URL = 'static/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

STATICFILES_DIRS = [
    BASE_DIR / "static"
]

SOCIALACCOUNT_PROVIDERS = {
    'yandex': {
        'SCOPE': ['login:info', 'login:email'],  
        'AUTH_PARAMS': {'access_type': 'online'},
    },
}

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

SITE_URL = "http://0.0.0.0:8000"

ACCOUNT_EMAIL_REQUIRED = True
ACCOUNT_UNIQUE_EMAIL = True
ACCOUNT_USERNAME_REQUIRED = False
ACCOUNT_AUTHENTICATION_METHOD = 'username_email' 
ACCOUNT_EMAIL_VERIFICATION = 'mandatory'

EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'

EMAIL_HOST = 'smtp.yandex.ru'
EMAIL_USE_TLS = True
EMAIL_USE_SSL = False
EMAIL_PORT = 587
EMAIL_HOST_USER = "mmorpg.notifications@yandex.ru"
EMAIL_HOST_PASSWORD = "jdjjfajfsoszoklw"
ACCOUNT_EMAIL_CONFIRMATION_EXPIRE_DAYS = 1  
ACCOUNT_EMAIL_CONFIRMATION_HMAC = True

DEFAULT_FROM_EMAIL = EMAIL_HOST_USER  
SERVER_EMAIL = EMAIL_HOST_USER  

ACCOUNT_LOGIN_BY_CODE_ENABLED = True  
ACCOUNT_LOGIN_BY_CODE_TIMEOUT = 900
SOCIALACCOUNT_LOGIN_ON_GET = True 
ACCOUNT_EMAIL_SUBJECT_PREFIX = 'news'

ACCOUNT_EMAIL_CONFIRMATION_ANONYMOUS_REDIRECT_URL = '/accounts/verify-email/' 





CELERY_BROKER_URL = 'redis://tepsR9JUJBVW6FLLhmDk2C3mCYCspt6P@redis-18788.c16.us-east-1-3.ec2.redns.redis-cloud.com:6379?ssl_cert_reqs=CERT_REQUIRED'
CELERY_RESULT_BACKEND = 'rediss://tepsR9JUJBVW6FLLhmDk2C3mCYCspt6P@redis-18788.c16.us-east-1-3.ec2.redns.redis-cloud.com:6379?ssl_cert_reqs=CERT_REQUIRED'



CELERY_ACCEPT_CONTENT = ['application/json']
CELERY_TASK_SERIALIZER = 'json'
CELERY_RESULT_SERIALIZER = 'json'

CELERY_TIMEZONE = 'UTC' 
CELERY_TASK_TRACK_STARTED = True 
CELERY_TASK_TIME_LIMIT = 10 * 60

CELERY_BROKER_CONNECTION_TIMEOUT = 10  
CELERY_BROKER_CONNECTION_RETRY = True
CELERY_BROKER_CONNECTION_MAX_RETRIES = 10








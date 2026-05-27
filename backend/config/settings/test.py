from .base import *

DEBUG = False

ALLOWED_HOSTS = ['127.0.0.1', 'localhost']

EMAIL_BACKEND = 'django.core.mail.backends.locmem.EmailBackend'
PASSWORD_HASHERS = [
    'django.contrib.auth.hashers.MD5PasswordHasher',
]

DATABASES['default']['NAME'] = os.getenv('POSTGRES_DB', 'django_learning') + '_test'

import os
from django.core.asgi import get_asgi_application

DJANGO_ENV = os.getenv('DJANGO_ENV', 'production').lower()
settings_map = {
    'development': 'config.settings.dev',
    'testing': 'config.settings.test',
    'staging': 'config.settings.staging',
    'production': 'config.settings.prod',
}

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    os.getenv('DJANGO_SETTINGS_MODULE', settings_map.get(DJANGO_ENV, 'config.settings.prod')),
)

application = get_asgi_application()

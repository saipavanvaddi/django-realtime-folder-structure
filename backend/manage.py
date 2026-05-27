#!/usr/bin/env python
import os
import sys

if __name__ == '__main__':
    DJANGO_ENV = os.getenv('DJANGO_ENV', 'development').lower()
    settings_map = {
        'development': 'config.settings.dev',
        'testing': 'config.settings.test',
        'staging': 'config.settings.staging',
        'production': 'config.settings.prod',
    }
    os.environ.setdefault(
        'DJANGO_SETTINGS_MODULE',
        os.getenv('DJANGO_SETTINGS_MODULE', settings_map.get(DJANGO_ENV, 'config.settings.dev')),
    )
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and available on your PYTHONPATH environment variable? "
            "Did you forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)

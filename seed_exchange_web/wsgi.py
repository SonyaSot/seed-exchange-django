"""WSGI точка входа Django."""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'seed_exchange_web.settings')
application = get_wsgi_application()

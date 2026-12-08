"""ASGI точка входа Django."""
import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'seed_exchange_web.settings')
application = get_asgi_application()

"""Маршрутизация на уровне всего проекта."""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('', include('homepage.urls')),
    path('seeds/', include('seed_catalog.urls')),
    path('offers/', include('trade_offers.urls')),
    path('exchanges/', include('exchange_history.urls')),
]
handler404 = 'homepage.views.page_not_found'

from django.conf import settings
if settings.DEBUG and 'debug_toolbar' in settings.INSTALLED_APPS:
    urlpatterns += [path('__debug__/', include('debug_toolbar.urls'))]

from django.conf import settings
from django.conf.urls.static import static
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

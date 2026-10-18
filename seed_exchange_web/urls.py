"""Маршрутизация на уровне всего проекта."""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('homepage.urls')),
    path('seeds/', include('seed_catalog.urls')),
    path('offers/', include('trade_offers.urls')),
    path('exchanges/', include('exchange_history.urls')),
]
handler404 = 'homepage.views.page_not_found'

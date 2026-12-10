"""ПР10: составные запросы через Q, связи и проверка SQL ORM."""
from django.db.models import Count, Q
from django.db import connection
from .models import Seed
from trade_offers.models import Offer
from exchange_history.models import Exchange

def search_active_or_tomato():
    return Offer.objects.filter(Q(status='open') | Q(seed__crop__icontains='Томат')).select_related('seed')

def busy_seeds():
    return Seed.objects.annotate(active_offers=Count('offers',filter=Q(offers__status='open'))).filter(active_offers__gt=0)

def exchanges_with_related():
    return Exchange.objects.select_related('offer__seed','requester_seed')

def sql_preview():
    queryset=search_active_or_tomato()
    return str(queryset.query)

"""ПР9: примеры запросов ORM, связанные с реальным каталогом семян."""
from django.db.models import Avg, Count, Max, Min, Q, Sum
from seed_catalog.models import Seed
from trade_offers.models import Offer
from exchange_history.models import Exchange

def examples():
    """Словарь с различными ORM QuerySet/агрегатами для демонстрации в shell."""
    return {
        '01_все_партии': Seed.objects.all(),
        '02_одна_партия': Seed.objects.filter(pk=1).first(),
        '03_в_наличии': Seed.objects.filter(quantity__gt=0),
        '04_текущий_урожай': Seed.objects.filter(harvest_year__gte=2025, quantity__gte=10),
        '05_с_открытыми_предложениями': Seed.objects.filter(offers__status='open').distinct(),
        '06_кроме_пустых': Seed.objects.exclude(quantity=0),
        '07_поиск_культуры': Seed.objects.filter(crop__icontains='том'),
        '08_поиск_по_двум_полям': Seed.objects.filter(Q(crop__icontains='огур') | Q(variety__icontains='черри')),
        '09_сортировка_по_количеству': Seed.objects.order_by('-quantity'),
        '10_сортировка_по_культуре_сорту': Seed.objects.order_by('crop', 'variety'),
        '11_связанные_предложения': Offer.objects.select_related('seed').all(),
        '12_связанные_обмены': Exchange.objects.select_related('offer__seed', 'requester_seed'),
        '13_предложения_по_культуре': Offer.objects.filter(seed__crop__icontains='Томат'),
        '14_группировка_культур': Seed.objects.values('crop').annotate(batches=Count('id'), amount=Sum('quantity')),
        '15_общая_статистика': Seed.objects.aggregate(total=Sum('quantity'), average=Avg('quantity'), smallest=Min('quantity'), largest=Max('quantity')),
        '16_счётчик_предложений': Seed.objects.annotate(offer_count=Count('offers')),
        '17_статусы': Offer.objects.values('status').annotate(amount=Count('id')),
        '18_первые_пять': Seed.objects.order_by('id')[:5],
    }

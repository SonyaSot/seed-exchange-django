"""Совместимые URL ПР7: страницы поиска и статистики теперь через Django ORM."""
from django.db.models import Avg, Count, Sum
from django.shortcuts import render
from seed_catalog.models import Seed
from trade_offers.models import Offer
from exchange_history.models import Exchange

def search(request):
    crop=request.GET.get('crop','').strip()
    raw_quantity=request.GET.get('min_quantity','').strip()
    error=None
    items=Seed.objects.all()
    if crop:
        items=items.filter(crop__icontains=crop)
    if raw_quantity:
        try:
            minimum=int(raw_quantity)
            if minimum < 0: raise ValueError
            items=items.filter(quantity__gte=minimum)
        except ValueError:
            error='Укажите неотрицательное целое количество.'
            items=Seed.objects.none()
    return render(request,'seed_catalog/search.html',{
        'seeds':items.order_by('crop','variety','pk'), 'crop':crop,
        'min_quantity':raw_quantity, 'error':error})

def stats(request):
    total=Seed.objects.aggregate(batches=Count('pk'), total_quantity=Sum('quantity'), average_quantity=Avg('quantity'))
    totals={'batches':total['batches'],'quantity':total['total_quantity'] or 0,'average':round(total['average_quantity'] or 0,2)}
    crops=Seed.objects.values('crop').annotate(batches=Count('pk'),amount=Sum('quantity')).order_by('crop')
    statuses=Offer.objects.values('status').annotate(amount=Count('pk')).order_by('status')
    offers=[{'id':o.pk, 'owner':o.seed.owner, 'crop':o.seed.crop, 'wanted_crop':o.wanted_crop, 'status':o.status} for o in Offer.objects.select_related('seed')]
    exchanges=[{'id':e.pk, 'requester':e.requester, 'offered_crop':e.offer.seed.crop, 'requester_crop':e.requester_seed.crop} for e in Exchange.objects.select_related('offer__seed','requester_seed')]
    return render(request,'seed_catalog/stats.html',{
        'totals':totals,'crops':crops,'statuses':statuses,'offers':offers,'exchanges':exchanges})

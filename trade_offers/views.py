"""Представления предложений обмена."""
from django.http import Http404
from django.shortcuts import render

from web_data import get_offers


def offer_list(request):
    return render(request, 'trade_offers/offer_list.html',
                  {'offers': get_offers()})


def offer_detail(request, offer_id: int):
    offer = next((item for item in get_offers()
                  if item.id == offer_id), None)
    if offer is None:
        raise Http404('Предложение не найдено')
    return render(request, 'trade_offers/offer_detail.html',
                  {'offer': offer})

"""Представления истории обменов."""
from django.http import Http404
from django.shortcuts import render

from web_data import get_exchanges


def exchange_list(request):
    return render(request, 'exchange_history/exchange_list.html',
                  {'exchanges': get_exchanges()})


def exchange_detail(request, exchange_id: int):
    exchange = next((item for item in get_exchanges()
                     if item.id == exchange_id), None)
    if exchange is None:
        raise Http404('Обмен не найден')
    return render(request, 'exchange_history/exchange_detail.html',
                  {'exchange': exchange})

"""Отображение записей совершённых обменов."""
from django.http import Http404, HttpResponse
from django.utils.html import escape

from homepage.views import page
from web_data import get_exchanges


def exchange_list(request):
    exchanges = get_exchanges()
    entries = ''.join(
        f'<li class="list-group-item"><a href="/exchanges/{item.id}/">'
        f'Обмен №{item.id}</a> — {escape(item.requester)}, '
        f'{item.requested_quantity} шт. на {item.offered_quantity} шт.'
        '</li>' for item in exchanges
    )
    content = ('<h1>История обменов</h1>'
               f'<ul class="list-group">{entries}</ul>'
               if exchanges else
               '<h1>История обменов</h1><p>Обменов пока нет.</p>')
    return HttpResponse(page('История обменов', content))


def exchange_detail(request, exchange_id: int):
    item = next((x for x in get_exchanges() if x.id == exchange_id), None)
    if item is None:
        raise Http404('Обмен не найден')
    content = (
        f'<h1>Обмен №{item.id}</h1>'
        f'<p>Предложение: <a href="/offers/{item.offer_id}/">'
        f'№{item.offer_id}</a></p>'
        f'<p>Участник: {escape(item.requester)}</p>'
        f'<p>Отдал: {item.requested_quantity} шт. '
        f'партии <a href="/seeds/{item.requester_seed_id}/">'
        f'№{item.requester_seed_id}</a></p>'
        f'<p>Получил: {item.offered_quantity} шт.</p>'
        f'<p>Соотношение: {item.ratio}</p>'
        f'<p>Статус: {escape(item.status)}</p>'
        '<a href="/exchanges/">← К истории</a>'
    )
    return HttpResponse(page(f'Обмен №{item.id}', content))

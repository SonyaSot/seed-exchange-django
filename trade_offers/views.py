"""Просмотр предложений обмена из JSON ПР3."""
from django.http import Http404, HttpResponse
from django.utils.html import escape

from homepage.views import page
from web_data import get_offers


def offer_list(request):
    offers = get_offers()
    cards = ''.join(
        '<div class="card mb-3"><div class="card-body">'
        f'<h5><a href="/offers/{offer.id}/">'
        f'Предложение №{offer.id}</a></h5>'
        f'<p>{escape(offer.seed.owner)} отдаёт '
        f'{escape(offer.seed.crop)} «{escape(offer.seed.variety)}» '
        f'— {offer.quantity} шт.</p>'
        f'<p>Взамен: {escape(offer.wanted_crop or "любая культура")}. '
        f'Статус: {escape(offer.status)}</p></div></div>'
        for offer in offers
    )
    content = ('<h1>Предложения обмена</h1>'
               + (cards or '<p>Предложений пока нет.</p>'))
    return HttpResponse(page('Предложения', content))


def offer_detail(request, offer_id: int):
    offer = next((row for row in get_offers() if row.id == offer_id), None)
    if offer is None:
        raise Http404('Предложение не найдено')
    content = (
        f'<h1>Предложение №{offer.id}</h1>'
        f'<p>Владелец: {escape(offer.seed.owner)}</p>'
        f'<p>Предлагает: <a href="/seeds/{offer.seed_id}/">'
        f'{escape(offer.seed.crop)} «{escape(offer.seed.variety)}»</a>, '
        f'{offer.quantity} шт.</p>'
        f'<p>Ищет: {escape(offer.wanted_crop or "любую культуру")}</p>'
        f'<p>Статус: {escape(offer.status)}</p>'
        '<a href="/offers/" class="btn btn-outline-success">'
        '← К предложениям</a>'
    )
    return HttpResponse(page(f'Предложение №{offer.id}', content))

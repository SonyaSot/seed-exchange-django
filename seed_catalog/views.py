"""Каталог партий семян из существующей объектной модели."""
from django.http import Http404, HttpResponse
from django.utils.html import escape

from homepage.views import page
from web_data import get_seeds


def seed_list(request):
    seeds = get_seeds()
    rows = ''.join(
        f'<tr><td><a href="/seeds/{seed.id}/">№{seed.id}</a></td>'
        f'<td>{escape(seed.owner)}</td><td>{escape(seed.crop)}</td>'
        f'<td>{escape(seed.variety)}</td><td>{seed.quantity}</td>'
        f'<td>{seed.harvest_year}</td></tr>'
        for seed in sorted(seeds.values(), key=lambda item: item.id)
    )
    content = (
        '<h1>Каталог семян</h1><p>Партии семян участников.</p>'
        '<div class="table-responsive"><table class="table table-striped">'
        '<thead><tr><th>ID</th><th>Владелец</th><th>Культура</th>'
        '<th>Сорт</th><th>Шт.</th><th>Год</th></tr></thead>'
        f'<tbody>{rows or "<tr><td colspan=6>Пока нет семян</td></tr>"}'
        '</tbody></table></div>'
    )
    return HttpResponse(page('Каталог семян', content))


def seed_detail(request, seed_id: int):
    seed = get_seeds().get(seed_id)
    if seed is None:
        raise Http404('Партия семян не найдена')
    content = (
        f'<h1>Партия семян №{seed.id}</h1>'
        f'<div class="card"><div class="card-body">'
        f'<p><b>Владелец:</b> {escape(seed.owner)}</p>'
        f'<p><b>Культура:</b> {escape(seed.crop)}</p>'
        f'<p><b>Сорт:</b> {escape(seed.variety)}</p>'
        f'<p><b>Количество:</b> {seed.quantity} шт.</p>'
        f'<p><b>Год урожая:</b> {seed.harvest_year}</p>'
        '</div></div><a href="/seeds/" class="btn btn-link mt-3">'
        '← К каталогу</a>'
    )
    return HttpResponse(page(f'Семена №{seed.id}', content))

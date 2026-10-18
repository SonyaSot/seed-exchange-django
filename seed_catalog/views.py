"""Представления партий семян: данные передаются через контекст."""
from django.http import Http404
from django.shortcuts import render

from web_data import get_seeds


def seed_list(request):
    seeds = sorted(get_seeds().values(), key=lambda seed: seed.id)
    return render(request, 'seed_catalog/seed_list.html', {'seeds': seeds})


def seed_detail(request, seed_id: int):
    seed = get_seeds().get(seed_id)
    if seed is None:
        raise Http404('Партия семян не найдена')
    return render(request, 'seed_catalog/seed_detail.html', {'seed': seed})

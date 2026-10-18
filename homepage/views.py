"""Общий HTML-каркас и главная страница (этап до шаблонов)."""
from django.http import HttpResponse
from django.urls import reverse
from django.utils.html import escape


def page(title: str, content: str) -> str:
    """Собрать HTML с Bootstrap и навигацией."""
    bootstrap = (
        'https://cdn.jsdelivr.net/npm/bootstrap@5.3.3'
        '/dist/css/bootstrap.min.css'
    )
    nav = ''.join(
        f'<a class="nav-link" href="{reverse(name)}">{label}</a>'
        for name, label in [
            ('index', 'Главная'), ('seeds', 'Семена'),
            ('offers', 'Предложения'), ('exchanges', 'История обменов')
        ]
    )
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} — Обмен семенами</title>
<link rel="stylesheet" href="{bootstrap}">
<style>
body {{ background: #f4f8f3; }}
.navbar {{ background: #285b43; }}
.nav-link {{ color: #ffffff; }}
.nav-link:hover {{ color: #e6ffba; }}
.card {{ border: 1px solid #d7e6d9; }}
</style>
</head>
<body>
<nav class="navbar mb-4"><div class="container">
<a class="navbar-brand text-white fw-bold" href="/">Обмен семенами</a>
<div class="nav">{nav}</div></div></nav>
<main class="container mb-5">{content}</main>
</body></html>"""


def index(request):
    content = """
    <div class="p-5 bg-white rounded-4 shadow-sm">
    <h1 class="display-5 fw-bold">Сервис обмена семенами</h1>
    <p class="lead">Каталог партий семян, предложения участников
    и история совершённых обменов.</p>
    <p>Данные загружаются из JSON проекта ПР3. На этапе ПР5 страницы
    доступны только для просмотра.</p>
    <a href="/seeds/" class="btn btn-success me-2">Каталог семян</a>
    <a href="/offers/" class="btn btn-outline-success me-2">
    Предложения</a>
    <a href="/exchanges/" class="btn btn-outline-secondary">
    История обменов</a></div>"""
    return HttpResponse(page('Главная', content))


def page_not_found(request, exception):
    content = ('<h1 class="text-danger">404 — страница не найдена</h1>'
               '<p>Проверьте адрес или вернитесь на главную.</p>'
               '<a class="btn btn-success" href="/">На главную</a>')
    return HttpResponse(page('Страница не найдена', content), status=404)

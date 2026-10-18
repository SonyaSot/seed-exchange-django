"""Проверки URL, HTML, данных и обработки 404 для Django."""
import os

import django
import pytest

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'seed_exchange_web.settings')
django.setup()

from django.test import Client, override_settings

import storage
from models import Seed


@pytest.fixture
def client():
    return Client()


def test_main_page(client):
    response = client.get('/')
    assert response.status_code == 200
    assert 'Сервис обмена семенами' in response.content.decode()
    assert '/seeds/' in response.content.decode()


def test_seed_pages_from_pr3_data(client, tmp_path, monkeypatch):
    path = str(tmp_path / 'seeds.json')
    storage.save_seeds({1: Seed(1, 'Анна', 'Томат', 'Черри', 30, 2025)}, path)
    # View импортирует get_seeds по имени, поэтому подменяем его там.
    monkeypatch.setattr('seed_catalog.views.get_seeds',
                        lambda: storage.load_seeds(path))
    listing = client.get('/seeds/')
    detail = client.get('/seeds/1/')
    assert listing.status_code == 200
    assert 'Черри' in listing.content.decode()
    assert detail.status_code == 200
    assert 'Анна' in detail.content.decode()
    assert client.get('/seeds/999/').status_code == 404


def test_offer_and_exchange_list_pages(client):
    assert client.get('/offers/').status_code == 200
    assert client.get('/exchanges/').status_code == 200


def test_dynamic_urls_and_404(client):
    assert client.get('/offers/999/').status_code == 404
    assert client.get('/exchanges/999/').status_code == 404
    with override_settings(DEBUG=False):
        response = client.get('/nonexistent/')
        assert response.status_code == 404
        assert 'страница не найдена' in response.content.decode()


def test_template_inheritance_and_named_navigation(client):
    """Главная работает через шаблон с общим меню и CSS."""
    response = client.get('/')
    assert response.status_code == 200
    html = response.content.decode()
    assert '/seeds/' in html
    assert '/offers/' in html
    assert '/exchanges/' in html
    assert '/static/homepage/css/style.css' in html
    assert 'Сервис обмена семенами' in html


def test_seed_template_empty_collection(client, monkeypatch):
    monkeypatch.setattr('seed_catalog.views.get_seeds', lambda: {})
    response = client.get('/seeds/')
    assert response.status_code == 200
    assert 'Пока нет семян' in response.content.decode()

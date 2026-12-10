"""Источник данных веб-сайта ПР7: SQLite (без Django ORM)."""
from db import queries
from models import Seed, Offer, Exchange


def get_seeds():
    return {item['id']: Seed.from_data(item) for item in queries.seeds()}


def get_offers():
    seeds = get_seeds()
    return [Offer.from_data(item, seeds) for item in queries.offers()]


def get_exchanges():
    seeds = get_seeds()
    offers = [Offer.from_data(item, seeds) for item in queries.offers()]
    return [Exchange.from_data(item, offers, seeds)
            for item in queries.exchanges()]

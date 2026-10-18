"""Чтение сущностей ПР3 из JSON для отображения на сайте."""
import storage


def get_seeds():
    return storage.load_seeds()


def get_offers():
    seeds = get_seeds()
    return storage.load_offers(seeds=seeds)


def get_exchanges():
    seeds = get_seeds()
    offers = storage.load_offers(seeds=seeds)
    return storage.load_exchanges(offers=offers, seeds=seeds)

"""Преобразование объектов в JSON и обратно; совместимость с ПР2."""
import json
import os

from models import Exchange, Offer, Seed

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
SEEDS_FILE = os.path.join(DATA_DIR, 'seeds.json')
OFFERS_FILE = os.path.join(DATA_DIR, 'offers.json')
EXCHANGES_FILE = os.path.join(DATA_DIR, 'exchanges.json')


def load_json(filename: str) -> list[dict]:
    try:
        with open(filename, encoding='utf-8') as file:
            data = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        raise ValueError(f'Файл {filename} повреждён: {error}') from error
    if not isinstance(data, list):
        raise ValueError(f'В файле {filename} ожидался список записей')
    return data


def save_json(filename: str, items: list[dict]) -> None:
    os.makedirs(os.path.dirname(filename) or '.', exist_ok=True)
    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(items, file, ensure_ascii=False, indent=2)


def load_seeds(filename: str = SEEDS_FILE) -> dict[int, Seed]:
    try:
        items = [Seed.from_data(row) for row in load_json(filename)]
        return {seed.id: seed for seed in items}
    except (KeyError, TypeError) as error:
        raise ValueError('Неверный формат данных о семенах') from error


def save_seeds(seeds: dict[int, Seed], filename: str = SEEDS_FILE) -> None:
    save_json(filename, [seed.to_data() for seed in seeds.values()])


def load_offers(filename: str = OFFERS_FILE,
                seeds: dict[int, Seed] | None = None) -> list[Offer]:
    if seeds is None:
        seeds = load_seeds()
    try:
        return [Offer.from_data(row, seeds) for row in load_json(filename)]
    except (KeyError, TypeError) as error:
        raise ValueError('Неверный формат предложений или связей') from error


def save_offers(offers: list[Offer], filename: str = OFFERS_FILE) -> None:
    save_json(filename, [offer.to_data() for offer in offers])


def load_exchanges(filename: str = EXCHANGES_FILE,
                   offers: list[Offer] | None = None,
                   seeds: dict[int, Seed] | None = None) -> list[Exchange]:
    if seeds is None:
        seeds = load_seeds()
    if offers is None:
        offers = load_offers(seeds=seeds)
    try:
        return [Exchange.from_data(row, offers, seeds)
                for row in load_json(filename)]
    except (KeyError, TypeError, StopIteration) as error:
        raise ValueError(
            'Неверный формат истории обменов или связей'
        ) from error


def save_exchanges(exchanges: list[Exchange],
                   filename: str = EXCHANGES_FILE) -> None:
    save_json(filename, [exchange.to_data() for exchange in exchanges])

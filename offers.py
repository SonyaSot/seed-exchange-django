"""Предложения и обмены: объектная версия функциональности ПР2."""
from typing import Iterator, Optional

from models import Exchange, Offer, Seed

MAX_SEED_AGE = 3
MAX_RATIO_DEVIATION = 0.5


def is_seed_fresh(harvest_year: int, current_year: int,
                  max_age: int = MAX_SEED_AGE) -> bool:
    return current_year - harvest_year <= max_age


def is_quantity_enough(available: int, required: int) -> bool:
    return available >= required


def calculate_exchange_ratio(offered_quantity: int,
                             requested_quantity: int) -> float:
    return (offered_quantity / requested_quantity
            if requested_quantity else 0.0)


def get_exchange_status(is_fresh: bool, is_enough: bool,
                        ratio: float) -> str:
    if not is_fresh:
        return 'Обмен невозможен: семена устарели'
    if not is_enough:
        return 'Обмен невозможен: недостаточно семян'
    if abs(1 - ratio) <= MAX_RATIO_DEVIATION:
        return 'Обмен возможен: условия равноценны'
    if ratio > 1:
        return 'Обмен возможен: вы отдаёте больше, чем получаете'
    return 'Обмен возможен: вы получаете больше, чем отдаёте'


def find_offer(offers: list[Offer], offer_id: int) -> Optional[Offer]:
    return next((offer for offer in offers if offer.id == offer_id), None)


def iter_open_offers(offers: list[Offer]) -> Iterator[Offer]:
    return (offer for offer in offers if offer.status == 'open')


def create_offer(offers: list[Offer], seeds: dict[int, Seed],
                 seed_id: int, quantity: int, wanted_crop: str,
                 current_year: int) -> Offer:
    seed = seeds.get(seed_id)
    if seed is None:
        raise ValueError(f'Партия семян №{seed_id} не найдена')
    if quantity <= 0:
        raise ValueError('Количество для обмена должно быть положительным')
    if not seed.is_fresh(current_year):
        raise ValueError('Семена устарели, предложение создать нельзя')
    if not seed.has_quantity(quantity):
        raise ValueError(
            f'В партии только {seed.quantity} шт., а нужно {quantity}'
        )
    offer = Offer(max((item.id for item in offers), default=0) + 1,
                  seed, quantity, wanted_crop.strip())
    offers.append(offer)
    return offer


def cancel_offer(offers: list[Offer], offer_id: int) -> Offer:
    offer = find_offer(offers, offer_id)
    if offer is None:
        raise ValueError(f'Предложение №{offer_id} не найдено')
    offer.cancel()
    return offer


def evaluate_exchange(seeds: dict[int, Seed], offer: Offer,
                      requester_seed_id: int, requested_quantity: int,
                      current_year: int) -> tuple[bool, bool, float]:
    requester_seed = seeds[requester_seed_id]
    fresh = (offer.seed.is_fresh(current_year)
             and requester_seed.is_fresh(current_year))
    enough = (offer.seed.has_quantity(offer.quantity)
              and requester_seed.has_quantity(requested_quantity))
    return fresh, enough, calculate_exchange_ratio(offer.quantity,
                                                   requested_quantity)


def check_exchange_status(seeds: dict[int, Seed], offer: Offer,
                          requester_seed_id: int, requested_quantity: int,
                          current_year: int) -> str:
    return get_exchange_status(*evaluate_exchange(
        seeds, offer, requester_seed_id, requested_quantity, current_year))


def perform_exchange(seeds: dict[int, Seed], offers: list[Offer],
                     exchanges: list[Exchange], offer_id: int,
                     requester: str, requester_seed_id: int,
                     requested_quantity: int, current_year: int) -> Exchange:
    offer = find_offer(offers, offer_id)
    if offer is None or offer.status != 'open':
        raise ValueError('Открытое предложение с таким номером не найдено')
    requester_seed = seeds.get(requester_seed_id)
    if requester_seed is None:
        raise ValueError(f'Партия семян №{requester_seed_id} не найдена')
    if requester_seed.owner != requester:
        raise ValueError('Эта партия семян принадлежит другому пользователю')
    if offer.seed.owner == requester:
        raise ValueError('Нельзя обмениваться с самим собой')
    if requested_quantity <= 0:
        raise ValueError('Количество должно быть положительным')
    fresh, enough, ratio = evaluate_exchange(
        seeds, offer, requester_seed_id, requested_quantity, current_year)
    status = get_exchange_status(fresh, enough, ratio)
    if not fresh or not enough:
        raise ValueError(status)
    # Уменьшение остатков и закрытие предложения выполняются только после
    # всех проверок: неудачная операция не должна изменять состояние.
    offer.seed.take(offer.quantity)
    requester_seed.take(requested_quantity)
    offer.close()
    exchange = Exchange(max((item.id for item in exchanges), default=0) + 1,
                        offer, requester, requester_seed, offer.quantity,
                        requested_quantity, round(ratio, 2), status)
    exchanges.append(exchange)
    return exchange


def get_exchange_stats(offers: list[Offer],
                       exchanges: list[Exchange]) -> dict:
    counts: dict[str, int] = {}
    for offer in offers:
        counts[offer.status] = counts.get(offer.status, 0) + 1
    return {'offers_by_status': counts, 'exchange_count': len(exchanges)}

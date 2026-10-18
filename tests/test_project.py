"""Тесты объектной модели и основных сценариев проекта ПР3."""
import pytest

import offers
import seeds as seeds_module
import storage
from models import Exchange, Offer, Seed


def sample():
    seeds = {}
    first = seeds_module.add_seed(seeds, 'Анна', 'Томат', 'Черри', 40, 2025)
    second = seeds_module.add_seed(seeds, 'Борис', 'Огурец', 'Муром', 50, 2025)
    return seeds, first, second


def test_seed_objects_and_search():
    seeds, first, _ = sample()
    assert isinstance(first, Seed)
    assert first.has_quantity(40)
    assert not first.has_quantity(41)
    assert seeds_module.find_seeds(seeds, 'чер') == [first]
    assert 'Томат' in str(first)


def test_offer_cancel_keeps_record():
    seeds, first, _ = sample()
    offers_list = []
    offer = offers.create_offer(offers_list, seeds, first.id, 15, 'Огурец',
                                2026)
    assert isinstance(offer, Offer)
    assert offer.seed is first
    offers.cancel_offer(offers_list, offer.id)
    assert offer.status == 'cancelled'
    assert len(offers_list) == 1
    assert list(offers.iter_open_offers(offers_list)) == []
    with pytest.raises(ValueError):
        offers.cancel_offer(offers_list, offer.id)


def test_exchange_updates_objects_and_history():
    seeds, first, second = sample()
    offers_list = [offers.create_offer([], seeds, first.id, 20,
                                       'Огурец', 2026)]
    history = []
    result = offers.perform_exchange(seeds, offers_list, history, 1,
                                     'Борис', second.id, 20, 2026)
    assert isinstance(result, Exchange)
    assert result.offer is offers_list[0]
    assert result.requester_seed is second
    assert first.quantity == 20
    assert second.quantity == 30
    assert offers_list[0].status == 'closed'
    assert history == [result]
    with pytest.raises(ValueError):
        offers.perform_exchange(seeds, offers_list, history, 1,
                                'Борис', second.id, 5, 2026)


def test_invalid_exchange_does_not_modify_state():
    seeds, first, second = sample()
    offers_list = [offers.create_offer([], seeds, first.id, 20,
                                       'Огурец', 2026)]
    with pytest.raises(ValueError):
        offers.perform_exchange(seeds, offers_list, [], 1,
                                'Борис', second.id, 100, 2026)
    assert (first.quantity, second.quantity) == (40, 50)
    assert offers_list[0].status == 'open'


def test_json_roundtrip_preserves_links(tmp_path):
    seeds, first, second = sample()
    offers_list = [offers.create_offer([], seeds, first.id, 20,
                                       'Огурец', 2026)]
    history = []
    offers.perform_exchange(seeds, offers_list, history, 1,
                            'Борис', second.id, 20, 2026)
    seed_file = str(tmp_path / 'seeds.json')
    offer_file = str(tmp_path / 'offers.json')
    exchange_file = str(tmp_path / 'exchanges.json')
    storage.save_seeds(seeds, seed_file)
    storage.save_offers(offers_list, offer_file)
    storage.save_exchanges(history, exchange_file)
    loaded_seeds = storage.load_seeds(seed_file)
    loaded_offers = storage.load_offers(offer_file, loaded_seeds)
    loaded_history = storage.load_exchanges(exchange_file, loaded_offers,
                                            loaded_seeds)
    assert loaded_offers[0].seed is loaded_seeds[first.id]
    assert loaded_history[0].offer is loaded_offers[0]
    assert loaded_history[0].requester_seed is loaded_seeds[second.id]
    assert loaded_seeds[first.id].quantity == 20


def test_missing_and_damaged_json(tmp_path):
    missing = str(tmp_path / 'missing.json')
    assert storage.load_seeds(missing) == {}
    invalid = tmp_path / 'broken.json'
    invalid.write_text('{oops', encoding='utf-8')
    with pytest.raises(ValueError):
        storage.load_seeds(str(invalid))

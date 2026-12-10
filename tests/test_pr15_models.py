import pytest
from django.db.models.deletion import ProtectedError
from seed_catalog.models import Seed
from trade_offers.models import Offer
from exchange_history.models import Exchange

@pytest.mark.django_db
def test_seed_fields(owned_seed,user):
    assert owned_seed.crop == 'Томат'
    assert owned_seed.owner_user == user
    assert 'Черри' in str(owned_seed)
@pytest.mark.django_db
def test_offer_foreign_key(active_offer,owned_seed):
    assert active_offer.seed_id == owned_seed.pk
    assert list(owned_seed.offers.all()) == [active_offer]
@pytest.mark.django_db
def test_exchange_relations(exchange,active_offer,other_seed):
    assert exchange.offer == active_offer
    assert exchange.requester_seed == other_seed
@pytest.mark.django_db
def test_protect_seed_with_offer(active_offer,owned_seed):
    with pytest.raises(ProtectedError):
        owned_seed.delete()
@pytest.mark.django_db
def test_positive_quantity_validation(owned_seed):
    from django.core.exceptions import ValidationError
    owned_seed.quantity=-1
    with pytest.raises(ValidationError):
        owned_seed.full_clean()

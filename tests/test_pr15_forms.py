import pytest
from seed_catalog.forms import SeedForm,SeedFilterForm
from trade_offers.forms import OfferForm
from exchange_history.forms import ExchangeForm

@pytest.mark.django_db
def test_seed_form_valid():
    form=SeedForm(data={'crop':'Перец','variety':'Сладкий','quantity':3,'harvest_year':2025})
    assert form.is_valid(),form.errors
@pytest.mark.django_db
@pytest.mark.parametrize('bad_year',[1899,2101])
def test_seed_form_bad_year(bad_year):
    form=SeedForm(data={'crop':'Томат','variety':'Черри','quantity':3,'harvest_year':bad_year})
    assert not form.is_valid()
    assert 'harvest_year' in form.errors
@pytest.mark.django_db
def test_filter_invalid_quantity():
    form=SeedFilterForm(data={'min_quantity':-4,'sort':'crop'})
    assert not form.is_valid()
@pytest.mark.django_db
def test_offer_exceeds_stock(owned_seed):
    form=OfferForm(data={'seed':owned_seed.pk,'quantity':999,'wanted_crop':'Огурец','status':'open'})
    assert not form.is_valid()
    assert 'quantity' in form.errors
@pytest.mark.django_db
def test_offer_valid(owned_seed):
    form=OfferForm(data={'seed':owned_seed.pk,'quantity':5,'wanted_crop':'Огурец','status':'open'})
    assert form.is_valid(),form.errors
@pytest.mark.django_db
def test_exchange_same_seed_rejected(active_offer,owned_seed):
    form=ExchangeForm(data={'offer':active_offer.pk,'requester_seed':owned_seed.pk,
        'offered_quantity':3,'requested_quantity':3,'status':'Обмен возможен'})
    assert not form.is_valid()
    assert 'requester_seed' in form.errors

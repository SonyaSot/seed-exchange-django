import pytest
from django.test import Client
from accounts.models import User
from seed_catalog.models import Seed
from trade_offers.models import Offer
from exchange_history.models import Exchange

@pytest.fixture
def client():
    return Client()
@pytest.fixture
def user(db):
    return User.objects.create_user(username='anna',password='StrongPass123',email='anna@example.org')
@pytest.fixture
def other_user(db):
    return User.objects.create_user(username='boris',password='StrongPass123')
@pytest.fixture
def owned_seed(user):
    return Seed.objects.create(owner='anna',owner_user=user,crop='Томат',variety='Черри',quantity=30,harvest_year=2025)
@pytest.fixture
def other_seed(other_user):
    return Seed.objects.create(owner='boris',owner_user=other_user,crop='Огурец',variety='Муромский',quantity=20,harvest_year=2024)
@pytest.fixture
def active_offer(owned_seed):
    return Offer.objects.create(seed=owned_seed,quantity=10,wanted_crop='Огурец',status='open')
@pytest.fixture
def exchange(active_offer,other_seed):
    return Exchange.objects.create(offer=active_offer,requester='boris',requester_seed=other_seed,offered_quantity=5,requested_quantity=5,ratio=1)

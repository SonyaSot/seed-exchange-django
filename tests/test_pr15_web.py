import pytest
from django.urls import reverse
from seed_catalog.models import Seed,SeedComment
from trade_offers.models import Offer

@pytest.mark.django_db
@pytest.mark.parametrize('name',['homepage:index','seed_catalog:list','seed_catalog:search','seed_catalog:stats','trade_offers:list','exchange_history:list'])
def test_public_pages(client,name):
    assert client.get(reverse(name)).status_code == 200
@pytest.mark.django_db
def test_seed_detail(client,owned_seed):
    response=client.get(reverse('seed_catalog:detail',args=[owned_seed.pk]))
    assert response.status_code == 200
    assert 'Томат' in response.content.decode()
@pytest.mark.django_db
def test_missing_seed_404(client):
    assert client.get(reverse('seed_catalog:detail',args=[99999])).status_code == 404
@pytest.mark.django_db
def test_pagination(client):
    for i in range(8):
        Seed.objects.create(owner='test',crop='Растение',variety=str(i),quantity=1,harvest_year=2025)
    response=client.get(reverse('seed_catalog:list'),{'page':2})
    assert response.status_code == 200
    assert response.context['page_obj'].number == 2
@pytest.mark.django_db
def test_filter_seed(client,owned_seed,other_seed):
    response=client.get(reverse('seed_catalog:list'),{'crop':'Томат'})
    assert response.status_code == 200
    assert owned_seed in list(response.context['seeds'])
    assert other_seed not in list(response.context['seeds'])
@pytest.mark.django_db
def test_create_requires_login(client):
    response=client.get(reverse('seed_catalog:create'))
    assert response.status_code == 302
    assert '/accounts/login/' in response.url
@pytest.mark.django_db
def test_seed_create_logged_in(client,user):
    client.force_login(user)
    response=client.post(reverse('seed_catalog:create'),{
        'crop':'Морковь','variety':'Нантская','quantity':20,'harvest_year':2025})
    assert response.status_code == 302
    seed=Seed.objects.get(crop='Морковь')
    assert seed.owner_user == user
    assert seed.owner == user.username
@pytest.mark.django_db
def test_owner_can_edit(client,user,owned_seed):
    client.force_login(user)
    url=reverse('seed_catalog:edit',args=[owned_seed.pk])
    response=client.post(url,{'crop':'Томат','variety':'Новый','quantity':15,'harvest_year':2025})
    assert response.status_code == 302
    owned_seed.refresh_from_db()
    assert owned_seed.variety == 'Новый'
@pytest.mark.django_db
def test_other_user_cannot_edit(client,other_user,owned_seed):
    client.force_login(other_user)
    assert client.get(reverse('seed_catalog:edit',args=[owned_seed.pk])).status_code == 404
@pytest.mark.django_db
def test_other_user_cannot_delete(client,other_user,owned_seed):
    client.force_login(other_user)
    assert client.post(reverse('seed_catalog:delete',args=[owned_seed.pk])).status_code == 404
    assert Seed.objects.filter(pk=owned_seed.pk).exists()
@pytest.mark.django_db
def test_owner_cannot_delete_linked_seed(client,user,owned_seed,active_offer):
    client.force_login(user)
    client.post(reverse('seed_catalog:delete',args=[owned_seed.pk]))
    assert Seed.objects.filter(pk=owned_seed.pk).exists()
@pytest.mark.django_db
def test_create_comment(client,user,owned_seed):
    client.force_login(user)
    response=client.post(reverse('seed_catalog:comment',args=[owned_seed.pk]),{'text':'Есть семена в наличии?'})
    assert response.status_code == 302
    assert SeedComment.objects.filter(seed=owned_seed,author=user).exists()
@pytest.mark.django_db
def test_comment_login_required(client,owned_seed):
    response=client.post(reverse('seed_catalog:comment',args=[owned_seed.pk]),{'text':'Тест'})
    assert response.status_code == 302
@pytest.mark.django_db
def test_offer_close_not_owner(client,other_user,active_offer):
    client.force_login(other_user)
    assert client.post(reverse('trade_offers:close',args=[active_offer.pk])).status_code == 404
    active_offer.refresh_from_db()
    assert active_offer.status == 'open'
@pytest.mark.django_db
def test_offer_close_owner(client,user,active_offer):
    client.force_login(user)
    assert client.post(reverse('trade_offers:close',args=[active_offer.pk])).status_code == 302
    active_offer.refresh_from_db()
    assert active_offer.status == 'closed'

import pytest
from django.urls import reverse
from django.core import mail
from django.test import override_settings
from accounts.models import User

@pytest.mark.django_db
def test_register(client):
    response=client.post(reverse('accounts:signup'),{
        'username':'newbie','email':'newbie@example.org',
        'password1':'VeryStrongPass123','password2':'VeryStrongPass123'})
    assert response.status_code == 302
    assert User.objects.filter(username='newbie').exists()
@pytest.mark.django_db
def test_login(client,user):
    response=client.post(reverse('accounts:login'),{'username':'anna','password':'StrongPass123'})
    assert response.status_code == 302
@pytest.mark.django_db
def test_bad_password(client,user):
    response=client.post(reverse('accounts:login'),{'username':'anna','password':'bad'})
    assert response.status_code == 200
    assert not response.wsgi_request.user.is_authenticated
@pytest.mark.django_db
def test_profile_requires_login(client):
    response=client.get(reverse('accounts:profile'))
    assert response.status_code == 302
@pytest.mark.django_db
def test_profile_edit(client,user):
    client.force_login(user)
    response=client.post(reverse('accounts:profile'),{
        'first_name':'Анна','last_name':'','email':'anna@example.org','city':'Казань','about':'Обмен'} )
    assert response.status_code == 302
    user.refresh_from_db()
    assert user.city == 'Казань'
@pytest.mark.django_db
def test_logout_requires_post(client,user):
    client.force_login(user)
    assert client.get(reverse('accounts:logout')).status_code == 405
    assert client.post(reverse('accounts:logout')).status_code == 302
@pytest.mark.django_db
@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
def test_password_reset_mail(client,user):
    response=client.post(reverse('accounts:password_reset'),{'email':'anna@example.org'})
    assert response.status_code == 302
    assert len(mail.outbox) == 1

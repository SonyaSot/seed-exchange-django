from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from seed_catalog.models import Seed

class AdminTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_superuser('admin','admin@example.test','testpassword123')
        self.client.force_login(self.user)

    def test_admin_index_and_models(self):
        self.assertEqual(self.client.get('/admin/').status_code,200)
        self.assertEqual(self.client.get('/admin/seed_catalog/seed/').status_code,200)
        self.assertEqual(self.client.get('/admin/trade_offers/offer/').status_code,200)
        self.assertEqual(self.client.get('/admin/exchange_history/exchange/').status_code,200)

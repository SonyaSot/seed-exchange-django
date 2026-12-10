from django.test import TestCase
from django.urls import reverse
from seed_catalog.models import Seed
from trade_offers.models import Offer
from exchange_history.models import Exchange

class SeedSiteTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.seed = Seed.objects.create(owner='Анна',crop='Томат',variety='Черри',quantity=30,harvest_year=2025)
        cls.other = Seed.objects.create(owner='Борис',crop='Огурец',variety='Муромский',quantity=35,harvest_year=2025)
        cls.offer = Offer.objects.create(seed=cls.seed,quantity=10,wanted_crop='Огурец')
        Exchange.objects.create(offer=cls.offer,requester='Борис',requester_seed=cls.other,
                                offered_quantity=10, requested_quantity=15, ratio=.67)

    def test_catalog_uses_orm(self):
        response=self.client.get(reverse('seed_catalog:list'))
        self.assertEqual(response.status_code,200)
        self.assertContains(response,'Черри')

    def test_filter(self):
        response=self.client.get(reverse('seed_catalog:list'),{'crop':'Томат'})
        self.assertContains(response,'Черри')
        self.assertNotContains(response,'Муромский')

    def test_detail_404(self):
        self.assertEqual(self.client.get(reverse('seed_catalog:detail',args=[999])).status_code,404)

    def test_search_and_stats(self):
        self.assertContains(self.client.get(reverse('seed_catalog:search'),{'crop':'Томат'}),'Томат')
        self.assertContains(self.client.get(reverse('seed_catalog:stats')),'30')

    def test_related_offer(self):
        self.assertContains(self.client.get(reverse('trade_offers:list')),'Анна')
        self.assertContains(self.client.get(reverse('exchange_history:list')),'Борис')

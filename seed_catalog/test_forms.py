from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from seed_catalog.models import Seed
from seed_catalog.forms import SeedForm, SeedFilterForm
from trade_offers.forms import OfferForm


class FormTests(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="testuser",
            password="TestPassword123"
        )
        self.client.force_login(self.user)

    def test_catalog_no_filters(self):
        Seed.objects.create(
            owner="Анна",
            crop="Томат",
            variety="Черри",
            quantity=10,
            harvest_year=2025
        )
        self.assertContains(
            self.client.get(reverse("seed_catalog:list")),
            "Черри"
        )

    def test_filter_validation(self):
        self.assertFalse(
            SeedFilterForm({"min_quantity": "-1"}).is_valid()
        )
        self.assertTrue(
            SeedFilterForm({"crop": "Томат"}).is_valid()
        )

    def test_create_and_edit_seed(self):
        data = {
            "owner": "Анна",
            "crop": "Томат",
            "variety": "Черри",
            "quantity": 10,
            "harvest_year": 2025
        }

        response = self.client.post(
            reverse("seed_catalog:create"), data
        )
        self.assertEqual(response.status_code, 302)

        seed = Seed.objects.get(crop="Томат")
        self.assertEqual(seed.owner_user, self.user)

        data["quantity"] = 12

        response = self.client.post(
            reverse("seed_catalog:edit", args=[seed.id]),
            data
        )
        self.assertEqual(response.status_code, 302)

        seed.refresh_from_db()
        self.assertEqual(seed.quantity, 12)

    def test_invalid_year(self):
        form = SeedForm(data={
            "owner": "Анна",
            "crop": "Томат",
            "variety": "Черри",
            "quantity": 10,
            "harvest_year": 1800
        })

        self.assertFalse(form.is_valid())

    def test_offer_more_than_stock(self):
        seed = Seed.objects.create(
            owner="Борис",
            owner_user=self.user,
            crop="Огурец",
            variety="Муромский",
            quantity=5,
            harvest_year=2025
        )

        form = OfferForm({
            "seed": seed.pk,
            "quantity": 10,
            "wanted_crop": "Перец",
            "status": "open"
        })

        self.assertFalse(form.is_valid())

    def test_delete_get_not_allowed(self):
        seed = Seed.objects.create(
            owner="Мария",
            owner_user=self.user,
            crop="Перец",
            variety="Сладкий",
            quantity=2,
            harvest_year=2025
        )

        response = self.client.get(
            reverse("seed_catalog:delete", args=[seed.pk])
        )

        self.assertEqual(response.status_code, 405)
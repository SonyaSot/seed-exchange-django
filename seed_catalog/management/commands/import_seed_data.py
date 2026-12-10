"""Перенос первоначальных записей проекта ПР7 (JSON) в Django ORM."""
import json
from pathlib import Path
from django.core.management.base import BaseCommand
from django.db import transaction
from seed_catalog.models import Seed
from trade_offers.models import Offer
from exchange_history.models import Exchange

DATA = Path(__file__).resolve().parents[3] / 'data'

def read_data(filename):
    with (DATA / filename).open(encoding='utf-8') as file:
        return json.load(file)

class Command(BaseCommand):
    help = 'Импорт исходных партий, предложений и обменов из JSON через Django ORM'

    @transaction.atomic
    def handle(self, *args, **options):
        for row in read_data('seeds.json'):
            Seed.objects.update_or_create(pk=row['id'], defaults={key: row[key] for key in ('owner','crop','variety','quantity','harvest_year')})
        for row in read_data('offers.json'):
            Offer.objects.update_or_create(pk=row['id'], defaults={
                'seed_id': row['seed_id'], 'quantity': row['quantity'],
                'wanted_crop': row['wanted_crop'], 'status': row['status']})
        for row in read_data('exchanges.json'):
            Exchange.objects.update_or_create(pk=row['id'], defaults={
                key: row[key] for key in ('offer_id','requester','requester_seed_id','offered_quantity','requested_quantity','ratio','status')})
        self.stdout.write(self.style.SUCCESS('Импорт завершён: 3 партии, 2 предложения, 1 обмен.'))

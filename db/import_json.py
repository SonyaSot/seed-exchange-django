"""Идемпотентный импорт предыдущих JSON-данных в SQLite."""
import json
from db.database import ROOT, get_connection


def read_json(name):
    with (ROOT / 'data' / name).open(encoding='utf-8') as file:
        return json.load(file)


def initialize():
    """Создать схему и обновить записи из JSON в одной транзакции."""
    seeds = read_json('seeds.json')
    offers = read_json('offers.json')
    exchanges = read_json('exchanges.json')
    with get_connection() as conn:
        schema = (ROOT / 'sql' / 'schema.sql').read_text(encoding='utf-8')
        conn.executescript(schema)
        try:
            conn.executemany("""INSERT OR REPLACE INTO seeds
                (id,owner,crop,variety,quantity,harvest_year)
                VALUES (?,?,?,?,?,?)""", [
                (s['id'], s['owner'], s['crop'], s['variety'],
                 s['quantity'], s['harvest_year']) for s in seeds
            ])
            conn.executemany("""INSERT OR REPLACE INTO offers
                (id,seed_id,quantity,wanted_crop,status)
                VALUES (?,?,?,?,?)""", [
                (o['id'], o['seed_id'], o['quantity'],
                 o['wanted_crop'], o['status']) for o in offers
            ])
            conn.executemany("""INSERT OR REPLACE INTO exchanges
                (id,offer_id,requester,requester_seed_id,offered_quantity,
                requested_quantity,ratio,status) VALUES (?,?,?,?,?,?,?,?)""", [
                (e['id'], e['offer_id'], e['requester'],
                 e['requester_seed_id'], e['offered_quantity'],
                 e['requested_quantity'], e['ratio'], e['status'])
                for e in exchanges
            ])
            conn.commit()
        except Exception:
            conn.rollback()
            raise


if __name__ == '__main__':
    initialize()
    print('SQLite: схема создана, данные из JSON импортированы.')

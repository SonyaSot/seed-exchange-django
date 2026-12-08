"""Параметризованные SQL-запросы для страниц Django."""
from db.database import fetch_all, fetch_one


def seeds(min_quantity=None, crop=None):
    sql = 'SELECT * FROM seeds WHERE 1=1'
    params = []
    if min_quantity is not None:
        sql += ' AND quantity >= ?'
        params.append(min_quantity)
    if crop:
        sql += ' AND crop LIKE ?'
        params.append('%' + crop + '%')
    return fetch_all(sql + ' ORDER BY crop, variety, id', params)


def seed_by_id(item_id):
    return fetch_one('SELECT * FROM seeds WHERE id = ?', (item_id,))


def offers():
    return fetch_all('SELECT * FROM offers ORDER BY id')


def offer_by_id(item_id):
    return fetch_one('SELECT * FROM offers WHERE id = ?', (item_id,))


def exchanges():
    return fetch_all('SELECT * FROM exchanges ORDER BY id')


def exchange_by_id(item_id):
    return fetch_one('SELECT * FROM exchanges WHERE id = ?', (item_id,))


def group_crops():
    return fetch_all("""SELECT crop, COUNT(*) AS batches,
        SUM(quantity) AS amount FROM seeds GROUP BY crop ORDER BY crop""")


def group_statuses():
    return fetch_all("""SELECT status, COUNT(*) AS amount FROM offers
        GROUP BY status ORDER BY status""")


def full_offers():
    return fetch_all("""SELECT o.id, s.crop, s.variety, s.owner,
        o.wanted_crop, o.quantity, o.status FROM offers o
        JOIN seeds s ON s.id = o.seed_id ORDER BY o.id""")


def full_exchanges():
    return fetch_all("""SELECT e.id, e.requester, e.status,
        s.crop AS offered_crop, rs.crop AS requester_crop FROM exchanges e
        JOIN offers o ON o.id = e.offer_id
        JOIN seeds s ON s.id = o.seed_id
        JOIN seeds rs ON rs.id = e.requester_seed_id ORDER BY e.id""")


def totals():
    return fetch_one("""SELECT COUNT(*) AS batches,
        COALESCE(SUM(quantity),0) AS quantity,
        ROUND(COALESCE(AVG(quantity),0),2) AS average
        FROM seeds""")

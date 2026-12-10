"""Соединение с SQLite и чтение именованных результатов."""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / 'data' / 'seed_exchange.sqlite'


def get_connection(db_path=None):
    """Открыть БД с поддержкой FK и доступа по именам полей."""
    conn = sqlite3.connect(str(db_path or DB_PATH))
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    return conn


def fetch_all(query, parameters=()):
    with get_connection() as conn:
        return [dict(row) for row in conn.execute(query, parameters)]


def fetch_one(query, parameters=()):
    with get_connection() as conn:
        row = conn.execute(query, parameters).fetchone()
        return dict(row) if row is not None else None

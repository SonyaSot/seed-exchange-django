PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS seeds (
 id INTEGER PRIMARY KEY, owner TEXT NOT NULL, crop TEXT NOT NULL,
 variety TEXT NOT NULL, quantity INTEGER NOT NULL CHECK(quantity >= 0),
 harvest_year INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS offers (
 id INTEGER PRIMARY KEY, seed_id INTEGER NOT NULL,
 quantity INTEGER NOT NULL CHECK(quantity > 0),
 wanted_crop TEXT NOT NULL, status TEXT NOT NULL
 CHECK(status IN ('open','closed','cancelled')),
 FOREIGN KEY(seed_id) REFERENCES seeds(id)
);
CREATE TABLE IF NOT EXISTS exchanges (
 id INTEGER PRIMARY KEY, offer_id INTEGER NOT NULL,
 requester TEXT NOT NULL, requester_seed_id INTEGER NOT NULL,
 offered_quantity INTEGER NOT NULL, requested_quantity INTEGER NOT NULL,
 ratio REAL NOT NULL, status TEXT NOT NULL,
 FOREIGN KEY(offer_id) REFERENCES offers(id),
 FOREIGN KEY(requester_seed_id) REFERENCES seeds(id)
);

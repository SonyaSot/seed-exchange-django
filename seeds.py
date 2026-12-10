"""Операции над коллекцией объектов Seed."""
from models import Seed


def add_seed(seeds: dict[int, Seed], owner: str, crop: str, variety: str,
             quantity: int, harvest_year: int) -> Seed:
    if quantity <= 0:
        raise ValueError('Количество семян должно быть положительным')
    seed = Seed(max(seeds, default=0) + 1, owner.strip(), crop.strip(),
                variety.strip(), quantity, harvest_year)
    seeds[seed.id] = seed
    return seed


def find_seeds(seeds: dict[int, Seed], query: str) -> list[Seed]:
    query = query.strip().lower()
    return [seed for seed in seeds.values()
            if query in seed.crop.lower() or query in seed.variety.lower()]


def check_seed_quantity(seeds: dict[int, Seed], seed_id: int,
                        min_quantity: int) -> bool:
    seed = seeds.get(seed_id)
    return seed is not None and seed.has_quantity(min_quantity)


def filter_seeds_by_quantity(seeds: dict[int, Seed],
                             min_quantity: int) -> list[Seed]:
    return [seed for seed in seeds.values()
            if seed.has_quantity(min_quantity)]


def sort_seeds(seeds: dict[int, Seed], field: str = 'quantity',
               reverse: bool = True) -> list[Seed]:
    return sorted(seeds.values(), key=lambda seed: getattr(seed, field),
                  reverse=reverse)


def get_seed_stats(seeds: dict[int, Seed]) -> dict:
    quantity_by_crop: dict[str, int] = {}
    owners = set()
    for seed in seeds.values():
        quantity_by_crop[seed.crop] = (quantity_by_crop.get(seed.crop, 0)
                                       + seed.quantity)
        owners.add(seed.owner)
    return {'seed_count': len(seeds), 'owner_count': len(owners),
            'quantity_by_crop': quantity_by_crop}

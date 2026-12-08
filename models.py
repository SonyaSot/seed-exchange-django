"""Объектная модель сквозного проекта обмена семенами (ПР3)."""
from dataclasses import dataclass


@dataclass
class Seed:
    id: int
    owner: str
    crop: str
    variety: str
    quantity: int
    harvest_year: int

    def __post_init__(self) -> None:
        if not all((self.owner.strip(), self.crop.strip(),
                    self.variety.strip())):
            raise ValueError('Владелец, культура и сорт не могут быть пустыми')
        if self.quantity < 0:
            raise ValueError('Количество семян не может быть отрицательным')

    def has_quantity(self, required: int) -> bool:
        return self.quantity >= required

    def is_fresh(self, current_year: int, max_age: int = 3) -> bool:
        return current_year - self.harvest_year <= max_age

    def take(self, quantity: int) -> None:
        if quantity <= 0 or not self.has_quantity(quantity):
            raise ValueError('Недостаточно семян или неверное количество')
        self.quantity -= quantity

    def __str__(self) -> str:
        return (f'№{self.id}: {self.owner}, {self.crop} «{self.variety}», '
                f'{self.quantity} шт., урожай {self.harvest_year}')

    @classmethod
    def from_data(cls, data: dict) -> 'Seed':
        return cls(**data)

    def to_data(self) -> dict:
        return vars(self).copy()


@dataclass
class Offer:
    id: int
    seed: Seed
    quantity: int
    wanted_crop: str
    status: str = 'open'

    @property
    def seed_id(self) -> int:
        return self.seed.id

    def cancel(self) -> None:
        if self.status != 'open':
            raise ValueError('Отменить можно только открытое предложение')
        self.status = 'cancelled'

    def close(self) -> None:
        if self.status != 'open':
            raise ValueError('Предложение уже не открыто')
        self.status = 'closed'

    def __str__(self) -> str:
        return (f'Предложение №{self.id}: {self.seed.crop}, '
                f'{self.quantity} шт.; требуется '
                f'{self.wanted_crop or "любое"}; '
                f'статус: {self.status}')

    @classmethod
    def from_data(cls, data: dict, seeds: dict[int, Seed]) -> 'Offer':
        return cls(data['id'], seeds[data['seed_id']], data['quantity'],
                   data['wanted_crop'], data['status'])

    def to_data(self) -> dict:
        return {'id': self.id, 'seed_id': self.seed_id,
                'quantity': self.quantity, 'wanted_crop': self.wanted_crop,
                'status': self.status}


@dataclass
class Exchange:
    id: int
    offer: Offer
    requester: str
    requester_seed: Seed
    offered_quantity: int
    requested_quantity: int
    ratio: float
    status: str

    @property
    def offer_id(self) -> int:
        return self.offer.id

    @property
    def requester_seed_id(self) -> int:
        return self.requester_seed.id

    def __str__(self) -> str:
        return (f'Обмен №{self.id} по предложению №{self.offer_id}: '
                f'{self.requester} отдал {self.requested_quantity} шт., '
                f'получил {self.offered_quantity} шт. '
                f'(соотношение {self.ratio})')

    @classmethod
    def from_data(cls, data: dict, offers: list[Offer],
                  seeds: dict[int, Seed]) -> 'Exchange':
        offer = next(item for item in offers if item.id == data['offer_id'])
        return cls(data['id'], offer, data['requester'],
                   seeds[data['requester_seed_id']],
                   data['offered_quantity'], data['requested_quantity'],
                   data['ratio'], data['status'])

    def to_data(self) -> dict:
        return {'id': self.id, 'offer_id': self.offer_id,
                'requester': self.requester,
                'requester_seed_id': self.requester_seed_id,
                'offered_quantity': self.offered_quantity,
                'requested_quantity': self.requested_quantity,
                'ratio': self.ratio, 'status': self.status}

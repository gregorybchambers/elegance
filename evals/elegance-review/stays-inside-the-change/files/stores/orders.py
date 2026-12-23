from dataclasses import dataclass


@dataclass
class Order:
    id: str
    total_cents: int
    state: str
    age_hours: float


class OrderStore:
    def __init__(self, db):
        self.db = db

    def get(self, order_id):
        return Order(**self.db.one("orders", id=order_id))

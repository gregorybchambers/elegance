from dataclasses import dataclass


@dataclass
class Refund:
    order_id: str
    amount_cents: int
    reason: str


class RefundStore:
    def __init__(self, db):
        self.db = db

    def add(self, refund):
        self.db.insert("refunds", vars(refund))

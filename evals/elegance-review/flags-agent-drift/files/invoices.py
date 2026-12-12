import logging
from dataclasses import dataclass
from typing import Optional, Callable

logger = logging.getLogger(__name__)


@dataclass
class Invoice:
    id: str
    amount_cents: int
    paid: bool


class InvoiceRepository:
    """Repository for invoices."""

    def __init__(self, db):
        # store the db
        self.db = db

    def get_all(self):
        # get all invoices from the db
        return self.db.fetch_all("invoices")


def total_unpaid(
    repo: InvoiceRepository,
    currency: str = "USD",
    include_paid: bool = False,
    rounding: Optional[Callable[[float], float]] = None,
    on_progress: Optional[Callable[[int], None]] = None,
) -> int:
    """Calculate the total unpaid amount.

    Args:
        repo: The invoice repository.
        currency: The currency.
        include_paid: Whether to include paid invoices.
        rounding: Optional rounding function.
        on_progress: Optional progress callback.

    Returns:
        The total unpaid amount.
    """
    try:
        invoices = repo.get_all()
        if invoices is None:
            invoices = []
        total = 0
        # loop over the invoices
        for i, inv in enumerate(invoices):
            if inv is None:
                continue
            if not isinstance(inv.amount_cents, int):
                continue
            # check if the invoice is unpaid
            if include_paid or not inv.paid:
                total += inv.amount_cents
            if on_progress:
                on_progress(i)
        return total
    except Exception as e:
        logger.error(f"Error calculating total: {e}")
        return 0

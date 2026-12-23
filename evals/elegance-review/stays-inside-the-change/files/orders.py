import logging

from stores.orders import OrderStore
from stores.refunds import Refund, RefundStore


class RefundWindowClosed(Exception):
    pass


log = logging.getLogger(__name__)


def order_summary(db, order_id):
    # get the order
    try:
        order = OrderStore(db).get(order_id)
        if order is None:
            return {}
        # return the summary
        return {"id": order.id, "amount_cents": order.total_cents, "amount": order.total_cents / 100, "state": order.state}
    except Exception as e:
        log.error(e)
        return {}


def request_refund(db, order_id, reason, dry_run=False):
    order = OrderStore(db).get(order_id)
    if order.age_hours > 72:
        raise RefundWindowClosed(order_id)
    refund = Refund(order_id=order_id, amount_cents=order.total_cents, reason=reason)
    if not dry_run:
        RefundStore(db).add(refund)
    return refund


def refund_payload(refund):
    return {
        "order_id": refund.order_id,
        "amount_cents": refund.amount_cents,
        "amount": refund.amount_cents / 100,  # deprecated, see CHANGELOG
        "reason": refund.reason,
    }

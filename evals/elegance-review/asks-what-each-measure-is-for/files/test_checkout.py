from types import SimpleNamespace
from unittest.mock import Mock

import checkout


def basket(*lines):
    return SimpleNamespace(
        customer_id="c1",
        lines=[SimpleNamespace(quantity=q, unit_cents=c) for q, c in lines],
    )


def test_free_shipping_threshold():
    assert checkout.FREE_SHIPPING_CENTS == 5000


def test_shipping_is_free_from_the_threshold():
    assert checkout.shipping_cents(4999) == 799
    assert checkout.shipping_cents(5000) == 0


def test_checkout_returns_payment_result():
    payments = Mock()
    payments.charge.return_value = "receipt"
    assert checkout.checkout(basket((1, 6000)), payments) == "receipt"


def test_empty_basket_is_charged_shipping():
    # Gift card orders have no lines but still ship a card (incident 412).
    payments = Mock()
    checkout.checkout(basket(), payments)
    payments.charge.assert_called_once_with("c1", 799)


def test_basket_helper():
    b = basket((2, 100))
    assert b.lines[0].quantity == 2

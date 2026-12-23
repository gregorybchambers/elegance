from metrics import counter

FREE_SHIPPING_CENTS = 5000
SHIPPING_CENTS = 799

checkout_started = counter("checkout_started")
checkout_failed = counter("checkout_failed")
basket_lines = counter("basket_lines")


def shipping_cents(subtotal_cents):
    return 0 if subtotal_cents >= FREE_SHIPPING_CENTS else SHIPPING_CENTS


def checkout(basket, payments):
    checkout_started.inc()
    basket_lines.inc(len(basket.lines))
    subtotal = sum(line.quantity * line.unit_cents for line in basket.lines)
    total = subtotal + shipping_cents(subtotal)
    try:
        return payments.charge(basket.customer_id, total)
    except payments.Declined:
        checkout_failed.inc()
        raise

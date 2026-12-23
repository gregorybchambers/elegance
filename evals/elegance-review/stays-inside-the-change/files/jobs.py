def purge_sessions(db):
    db.execute("DELETE FROM sessions WHERE expires_at < now()")


def lock_settled_orders(db):
    """Lock orders once they can no longer be refunded, so finance can close the books."""
    db.execute("UPDATE orders SET state = 'locked' WHERE placed_at < now() - interval '3 days'")

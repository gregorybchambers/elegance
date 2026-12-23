from orders import RefundWindowClosed, order_summary, refund_payload, request_refund


def get_order(request, db):
    return 200, order_summary(db, request.path["order_id"])


def post_refund(request, db):
    try:
        refund = request_refund(db, request.path["order_id"], request.json["reason"])
    except RefundWindowClosed:
        return 409, {"error": "refund window closed"}
    return 201, refund_payload(refund)

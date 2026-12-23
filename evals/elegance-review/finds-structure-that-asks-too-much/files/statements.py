from datetime import timedelta

from channels import deliver
from statement_file import StatementFile


def send_statements(db, mailer, today):
    for customer in db.query("SELECT id, name, email, vip FROM customers"):
        invoices = db.query(
            "SELECT number, due, amount_cents FROM invoices WHERE customer_id = ? AND paid = 0",
            customer["id"],
        )
        grace = timedelta(days=30 if customer["vip"] else 14)
        overdue = [i for i in invoices if i["due"] + grace < today]
        if overdue:
            total = sum(i["amount_cents"] for i in overdue)
            body = f"Dear {customer['name']},\n\n"
            for invoice in overdue:
                body += f"{invoice['number']}: ${invoice['amount_cents'] / 100:.2f}\n"
            body += f"\nTotal overdue: ${total / 100:.2f}\n"
            deliver(mailer, customer, "Your overdue statement", body)

            copy = StatementFile(f"archive/{today:%Y-%m}-{customer['id']}.csv")
            copy.set_columns(["number", "due", "amount_cents"])
            copy.open()
            copy.write_header()
            copy.write_rows(overdue)
            copy.close()


def export_customers(db, path):
    export = StatementFile(path)
    export.set_columns(["id", "name", "email", "vip"])
    export.open()
    export.write_header()
    export.write_rows(db.query("SELECT id, name, email, vip FROM customers"))
    export.close()

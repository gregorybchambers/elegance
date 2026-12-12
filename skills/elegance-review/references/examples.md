# Examples for elegance-review

One before and after for each principle in SKILL.md.

## Earn every part

Before:

```
class EmailSenderFactory:
    def create(self, config: SenderConfig) -> EmailSender:
        return SmtpEmailSender(config.host, config.port)

sender = EmailSenderFactory().create(SenderConfig(host, port))
sender.send(message)
```

After:

```
smtp.send(message, host, port)
```

## Measure what answers a question

Before:

```
def test_report_builder_init():
    builder = ReportBuilder()
    assert builder is not None
```

After:

```
def test_refunded_orders_are_excluded_from_revenue():
    orders = [order(amount=100), order(amount=40, refunded=True)]
    assert net_revenue(orders) == 100
```

## Make modules deep

Before:

```
client = HttpClient()
client.set_retries(3)
client.set_backoff(ExponentialBackoff(base=0.5))
client.set_timeout(10)
response = client.get(url)
response.raise_for_status()
data = response.json()
```

After:

```
data = fetch_json(url)
```

## Keep concerns apart

Before:

```
def monthly_report(month):
    rows = db.query("SELECT amount FROM invoices WHERE month = ?", month)
    total = sum(row.amount for row in rows)
    print(f"<h1>{month}</h1><p>Total: {total}</p>")
```

After:

```
invoices = load_invoices(db, month)
total = sum(invoice.amount for invoice in invoices)
page = render_report(month, total)
```

## Make illegal states unrepresentable

Before:

```
type Request = {
  status: "loading" | "ok" | "error";
  data?: User;
  error?: string;
};
```

After:

```
type Request =
  | { status: "loading" }
  | { status: "ok"; data: User }
  | { status: "error"; error: string };
```

## Keep one source of truth

Before:

```
ROLES = ["admin", "editor", "viewer"]

def check_role(role):
    if role not in ("admin", "editor", "viewer"):
        raise ValueError(role)
```

After:

```
class Role(Enum):
    ADMIN = "admin"
    EDITOR = "editor"
    VIEWER = "viewer"

role = Role(raw_role)
```

## Keep behavior local

Before:

```
# rules.py
RULES = {"signup": [not_empty("email"), max_length("name", 80)]}

# views.py
def signup(form):
    validate("signup", form)
```

After:

```
def signup(form):
    email = require(form, "email")
    name = require(form, "name", max_length=80)
```

## Let names do the documenting

Before:

```
# check if the event id is in the seen set
if e.id in seen:  # already processed
    return  # skip
```

After:

```
# Stripe resends a webhook for up to three days.
if event.id in processed_events:
    return
```

## Grow from evidence

Before:

```
def export(data, fmt="csv", delimiter=",", encoding="utf-8",
           compress=False, plugin=None, on_progress=None):
    ...
```

After:

```
def export_csv(data) -> str:
    ...
```

## Prefer plain to clever

Before:

```
flags = {k.lstrip("-"): v for k, v in (a.split("=") for a in args if "=" in a)} | {a.lstrip("-"): True for a in args if "=" not in a}
```

After:

```
flags = {}
for arg in args:
    key, has_value, value = arg.partition("=")
    flags[key.lstrip("-")] = value if has_value else True
```

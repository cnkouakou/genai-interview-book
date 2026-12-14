# Q87: the agent PROPOSES a refund; plain code decides.
# Runs with plain Python.
from datetime import date

ORDERS = {"A-1": {"customer": "c7", "amount": 60.0,
                  "date": date(2026, 11, 28), "refunded": 0},
          "A-2": {"customer": "c7", "amount": 900.0,
                  "date": date(2026, 9, 1), "refunded": 0}}

AUTO_LIMIT = 100.0     # agent may refund up to this alone
WINDOW_DAYS = 60

def decide(customer, order_id, amount, today):
    o = ORDERS.get(order_id)
    if o is None or o["customer"] != customer:
        return "deny", "order not found for this customer"
    if amount <= 0 or amount > o["amount"] - o["refunded"]:
        return "deny", "amount exceeds what can be refunded"
    if (today - o["date"]).days > WINDOW_DAYS:
        return "human", "outside refund window"
    if amount > AUTO_LIMIT:
        return "human", "above automatic limit"
    o["refunded"] += amount  # + idempotency key
    return "refund", f"refunded ${amount:.2f}"

today = date(2026, 12, 10)
# What the agent asked for, as structured tool calls
for req in [("c7", "A-1", 60.0), ("c7", "A-1", 20.0),
            ("c9", "A-1", 10.0), ("c7", "A-2", 900.0)]:
    print(req, "->", decide(*req, today))

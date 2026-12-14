# Q54: find WHICH tools the agent confuses, from an
# evaluation set or labeled logs. Runs with plain Python.
from collections import Counter

# (request, tool it should use, tool it chose)
LOG = [
    ("what did I spend on food", "list_transactions",
     "list_transactions"),
    ("show my last 5 payments", "list_transactions",
     "list_transactions"),
    ("how much money do I have", "get_balance",
     "get_balance"),
    ("money spent this week", "list_transactions",
     "get_balance"),
    ("am I overdrawn", "get_balance", "get_balance"),
    ("recent card activity", "list_transactions",
     "list_transactions"),
    ("where did my money go", "list_transactions",
     "get_balance"),
    ("current balance please", "get_balance",
     "get_balance"),
    ("freeze my card", "freeze_card", "freeze_card"),
    ("block my card now", "freeze_card", "freeze_card"),
]

wrong = [(exp, got, q) for q, exp, got in LOG if exp != got]
print(f"wrong tool: {len(wrong)}/{len(LOG)} "
      f"({len(wrong) / len(LOG):.0%})")
pairs = Counter((e, g) for e, g, _ in wrong)
for (expected, got), n in pairs.most_common():
    print(f"  {n}x expected {expected}, got {got}")
for e, g, q in wrong:
    print(f"    e.g. {q!r}")
# All errors are one pair: the two descriptions overlap
# on the word "money". Fix those two descriptions first.

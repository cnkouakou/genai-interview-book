# Q95: score a transaction, then explain the alert with
# reason codes. A model may turn the codes into prose,
# but it never invents the reasons.
# Setup:  pip install numpy
import numpy as np

history = np.array([42, 18, 65, 30, 55, 25, 40, 38])
txn = {"amount": 2400.0, "country": "PT",
       "home_country": "US", "txns_last_hour": 6,
       "new_merchant": True}

features = {
    # Capped, so one feature cannot dominate the score
    "amount_zscore": min(5.0, (txn["amount"]
                               - history.mean())
                         / history.std()),
    "foreign_country": float(txn["country"]
                             != txn["home_country"]),
    "velocity": txn["txns_last_hour"] / 2,
    "new_merchant": float(txn["new_merchant"]),
}
WEIGHTS = {"amount_zscore": 0.5, "foreign_country": 1.2,
           "velocity": 0.5, "new_merchant": 0.6}
REASONS = {
    "amount_zscore": "Amount far above this customer's usual",
    "foreign_country": "Card used outside home country",
    "velocity": "Many transactions in the last hour",
    "new_merchant": "First purchase at this merchant",
}

parts = {k: WEIGHTS[k] * v for k, v in features.items()}
score = 1 / (1 + np.exp(-(sum(parts.values()) - 4)))
print(f"risk score {score:.2f} -> "
      f"{'ALERT' if score > 0.7 else 'pass'}")
for k, v in sorted(parts.items(), key=lambda x: -x[1]):
    if v > 0.3:
        print(f"  {v:4.1f}  {REASONS[k]}")

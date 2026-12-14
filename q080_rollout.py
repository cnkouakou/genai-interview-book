# Q80: shadow, then canary, then full rollout, with an
# automatic rollback rule. Runs with plain Python.
import hashlib
import random

def bucket(user_id):
    # Stable 0-99 bucket: a user always gets the same model
    h = hashlib.sha256(user_id.encode()).hexdigest()
    return int(h, 16) % 100

def pick_model(user_id, canary_percent):
    return ("new" if bucket(user_id) < canary_percent
            else "current")

# 1. Shadow: the new model answers in the background;
#    users only see the current model's answer.
random.seed(5)
agree = sum(random.random() < 0.93 for _ in range(1000))
print(f"shadow agreement with current model: {agree / 10:.1f}%")

# 2. Canary: increase traffic in steps; roll back if a
#    guardrail metric breaks its limit.
LIMIT = {"error_rate": 0.02, "thumbs_down": 0.12}
observed = {1: {"error_rate": 0.010, "thumbs_down": 0.09},
            5: {"error_rate": 0.012, "thumbs_down": 0.10},
            25: {"error_rate": 0.031, "thumbs_down": 0.11}}

for pct in (1, 5, 25, 50, 100):
    m = observed.get(pct, {})
    broken = [k for k, v in m.items() if v > LIMIT[k]]
    if broken:
        why = ", ".join(broken)
        print(f"{pct:3}% canary: ROLLBACK ({why})")
        break
    print(f"{pct:3}% canary: healthy, continue")

users = [f"user{i}" for i in range(1000)]
share = sum(pick_model(u, 5) == "new" for u in users) / 10
print(f"check: {share:.1f}% of users on the new model at 5%")

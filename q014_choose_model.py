# Q14: choose between candidate models with hard limits
# first, then a weighted score.
# The numbers below are illustrative; measure your own.
candidates = {
    "Model A": dict(quality=0.91, p95_ms=2400,
                    cost_1k=4.10, in_region=True),
    "Model B": dict(quality=0.87, p95_ms=900,
                    cost_1k=0.60, in_region=True),
    "Model C": dict(quality=0.93, p95_ms=3100,
                    cost_1k=6.80, in_region=False),
}

# 1. Hard requirements: fail one and you are out
LIMITS = dict(min_quality=0.85, max_p95_ms=2500,
              must_be_in_region=True)

def passes(m):
    return (m["quality"] >= LIMITS["min_quality"]
            and m["p95_ms"] <= LIMITS["max_p95_ms"]
            and m["in_region"])

# 2. Weighted score on what is left (higher is better)
WEIGHTS = dict(quality=0.5, speed=0.2, cost=0.3)

def score(m):
    speed = 1 - m["p95_ms"] / LIMITS["max_p95_ms"]
    cheap = 1 - m["cost_1k"] / 10
    return (WEIGHTS["quality"] * m["quality"]
            + WEIGHTS["speed"] * speed
            + WEIGHTS["cost"] * cheap)

for name, m in candidates.items():
    if not passes(m):
        print(f"{name}: rejected (fails a hard limit)")
    else:
        print(f"{name}: score {score(m):.3f}")

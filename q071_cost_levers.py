# Q71: where the money goes in one request, and what
# each lever saves. Example prices (USD per million
# tokens); use your provider's current prices.
PRICE = {"large": {"in": 2.50, "cached": 0.25, "out": 10.0},
         "small": {"in": 0.15, "cached": 0.015, "out": 0.60}}

def cost(req, model="large"):
    p = PRICE[model]
    fresh = req["history"] + req["chunks"] + req["question"]
    cached = req["system"] if req["cache"] else 0
    fresh += 0 if req["cache"] else req["system"]
    return (fresh * p["in"] + cached * p["cached"]
            + req["output"] * p["out"]) / 1e6

base = dict(system=2500, history=3000, chunks=4000,
            question=60, output=600, cache=False)
start = cost(base)
print(f"today: ${start * 1e6:,.0f} per million requests")

steps = [
    ("cache the system prompt", dict(cache=True)),
    ("summarize old history", dict(history=800)),
    ("re-rank, send 4 chunks not 8", dict(chunks=2000)),
    ("shorter answers (format rule)", dict(output=350)),
]
req = dict(base)
for name, change in steps:
    req.update(change)
    print(f"+ {name:30} ${cost(req) * 1e6:>8,.0f}")

# Route 60% of requests (the easy ones) to a small model
mixed = 0.4 * cost(req) + 0.6 * cost(req, "small")
print(f"+ {'route 60% to small model':30} "
      f"${mixed * 1e6:>8,.0f}")
print(f"saving: {1 - mixed / start:.0%}")

# Q78: one structured log record per request, and the
# dashboard numbers computed from those records.
# Runs with plain Python; records are simulated.
import random
import statistics

random.seed(3)
records = [{
    "request_id": f"r{i}", "prompt_version": "support@v7",
    "model": "model-x-2026-10", "latency_ms":
        int(random.lognormvariate(7.2, 0.4)),
    "tokens_in": random.randint(1500, 4000),
    "tokens_out": random.randint(100, 600),
    "error": random.random() < 0.01,
    "guardrail": random.choice(["allow"] * 30 + ["block"]),
    "feedback": random.choice([None] * 8 + ["up"] * 4
                              + ["down"]),
} for i in range(5000)]

def p95(xs):
    return statistics.quantiles(xs, n=20)[-1]

lat = [r["latency_ms"] for r in records if not r["error"]]
cost = sum(r["tokens_in"] * 2.5 + r["tokens_out"] * 10
           for r in records) / 1e6
fb = [r["feedback"] for r in records if r["feedback"]]

print(f"requests        {len(records)}")
n = len(records)
errors = sum(r["error"] for r in records)
blocks = sum(r["guardrail"] == "block" for r in records)
print(f"error rate      {errors / n:.1%}")
print(f"latency p50/p95 {statistics.median(lat):.0f} / "
      f"{p95(lat):.0f} ms")
print(f"guardrail block {blocks / n:.1%}")
print(f"thumbs down     {fb.count('down') / len(fb):.0%} "
      f"of rated")
print(f"cost            ${cost:,.2f} (example prices)")

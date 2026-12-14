# Q15: compare two models on your own test cases.
# Runs offline with the fake models below; replace them
# with real API calls (see Question 10).
import statistics
import time

TESTS = [
    {"q": "Capital of France?", "must": ["paris"]},
    {"q": "Max PTO carry-over?", "must": ["40 hours"]},
    {"q": "Is MFA needed for VPN?", "must": ["yes"]},
]

def model_a(q):
    time.sleep(0.05)
    return {"Capital of France?": "Paris.",
            "Max PTO carry-over?": "Up to 40 hours.",
            "Is MFA needed for VPN?": "Yes.",
            }.get(q, "I am not sure.")

def model_b(q):
    time.sleep(0.02)
    return {"Capital of France?": "It is Paris.",
            "Is MFA needed for VPN?": "Yes, always.",
            }.get(q, "Five days.")

def run(model):
    passed, times = 0, []
    for t in TESTS:
        start = time.perf_counter()
        answer = model(t["q"]).lower()
        times.append(time.perf_counter() - start)
        passed += all(m in answer for m in t["must"])
    return passed, statistics.median(times) * 1000

for name, model in [("A", model_a), ("B", model_b)]:
    passed, ms = run(model)
    print(f"model {name}: {passed}/{len(TESTS)} passed, "
          f"median {ms:.0f} ms")

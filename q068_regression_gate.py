# Q68: a CI gate. Compare new eval scores with the
# approved baseline; fail the build if any metric drops.
# Runs with plain Python. Exit code 1 fails the CI job.
import json
import sys

BASELINE = {"answer_accuracy": 0.86, "faithfulness": 0.93,
            "refusal_correct": 0.99, "json_valid": 1.00,
            "p95_latency_s": 3.1}
# Allowed change before we fail (negative = drop)
TOLERANCE = {"answer_accuracy": -0.02, "faithfulness": -0.02,
             "refusal_correct": 0.0, "json_valid": 0.0,
             "p95_latency_s": +0.5}
HIGHER_IS_BETTER = {"p95_latency_s": False}

def gate(new):
    failures = []
    for metric, base in BASELINE.items():
        change = new[metric] - base
        if HIGHER_IS_BETTER.get(metric, True):
            bad = change < TOLERANCE[metric]
        else:
            bad = change > TOLERANCE[metric]
        mark = "FAIL" if bad else "ok"
        print(f"{metric:16} {base:5.2f} -> {new[metric]:5.2f}"
              f"  {mark}")
        if bad:
            failures.append(metric)
    return failures

# In CI, load this from the eval run's output file
new_scores = {"answer_accuracy": 0.88, "faithfulness": 0.94,
              "refusal_correct": 0.97, "json_valid": 1.00,
              "p95_latency_s": 3.3}
failed = gate(new_scores)
print(json.dumps({"failed": failed}))
sys.exit(1 if failed else 0)

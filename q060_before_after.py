# Q60: did fine-tuning help? Compare both models on the
# SAME held-out test set, with a confidence interval.
# Setup:  pip install numpy
import numpy as np

rng = np.random.default_rng(1)
n = 200
# 1 = answer judged correct, 0 = wrong (per test case).
# Simulated here; use your real graded results.
base = rng.binomial(1, 0.71, n)
u = rng.random(n)
tuned = base.copy()
tuned[(base == 0) & (u < 0.45)] = 1    # fixed by tuning
tuned[(base == 1) & (u < 0.04)] = 0    # broken by tuning

diff = tuned.mean() - base.mean()
wins = int(((tuned == 1) & (base == 0)).sum())
losses = int(((tuned == 0) & (base == 1)).sum())

# Paired bootstrap: resample test cases, keep pairs
boot = []
for _ in range(5000):
    idx = rng.integers(0, n, n)
    boot.append(tuned[idx].mean() - base[idx].mean())
low, high = np.percentile(boot, [2.5, 97.5])

print(f"base {base.mean():.1%}  tuned {tuned.mean():.1%}  "
      f"diff {diff:+.1%}")
print(f"95% interval for the gain: {low:+.1%} to {high:+.1%}")
print(f"cases improved {wins}, cases broken {losses}")
# Read the broken cases before you ship.

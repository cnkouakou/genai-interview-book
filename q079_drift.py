# Q79: detect drift by comparing this week with a
# reference week, using the Population Stability Index.
# Setup:  pip install numpy
import numpy as np

def psi(expected, actual, eps=1e-6):
    e = np.asarray(expected) / sum(expected) + eps
    a = np.asarray(actual) / sum(actual) + eps
    return float(np.sum((a - e) * np.log(a / e)))

topics = ["cards", "billing", "access", "loans", "fraud"]
reference = [3000, 2500, 2000, 1500, 200]
this_week = [2900, 2400, 1900, 1400, 1300]   # fraud spike

score = psi(reference, this_week)
level = ("stable" if score < 0.1 else
         "watch" if score < 0.25 else "investigate")
print(f"topic PSI {score:.3f} -> {level}")
for t, r, w in zip(topics, reference, this_week):
    r_share, w_share = r / sum(reference), w / sum(this_week)
    print(f"  {t:8} {r_share:5.1%} -> {w_share:5.1%}")

# Output-side signals: a sudden change often means the
# provider updated the model, or a prompt changed.
before = {"avg answer words": 64, "refusal rate": 0.020}
after = {"avg answer words": 91, "refusal rate": 0.061}
for k in before:
    change = after[k] / before[k] - 1
    print(f"{k:17} {before[k]} -> {after[k]} ({change:+.0%})")

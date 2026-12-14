# Q7: how temperature, top-k and top-p reshape choices.
# Setup:  pip install numpy
import numpy as np

words = ["approved", "denied", "pending", "lost", "banana"]
logits = np.array([4.0, 3.2, 2.5, 1.0, -1.0])

def probs(logits, temperature=1.0, top_k=None, top_p=None):
    z = logits / temperature
    p = np.exp(z - z.max())
    p /= p.sum()
    order = np.argsort(p)[::-1]          # most likely first
    keep = np.ones_like(p, dtype=bool)
    if top_k is not None:
        keep[order[top_k:]] = False
    if top_p is not None:
        cumulative = np.cumsum(p[order])
        cut = np.searchsorted(cumulative, top_p) + 1
        keep[order[cut:]] = False
    p = np.where(keep, p, 0.0)
    return p / p.sum()

settings = {
    "T=1.0": dict(),
    "T=0.2": dict(temperature=0.2),
    "T=1.5": dict(temperature=1.5),
    "top_k=2": dict(top_k=2),
    "top_p=0.9": dict(top_p=0.9),
}
print(" " * 10 + "".join(f"{w:>10}" for w in words))
for name, kw in settings.items():
    row = probs(logits, **kw)
    print(f"{name:10}" + "".join(f"{x:10.2f}" for x in row))

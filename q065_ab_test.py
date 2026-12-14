# Q65: read an A/B test of an LLM feature: main metric,
# significance and guardrails. Runs with plain Python.
from math import erf, sqrt

def two_proportion_test(x1, n1, x2, n2):
    p1, p2 = x1 / n1, x2 / n2
    p = (x1 + x2) / (n1 + n2)
    se = sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    z = (p2 - p1) / se
    p_value = 2 * (1 - 0.5 * (1 + erf(abs(z) / sqrt(2))))
    return p2 - p1, p_value

# Main metric: conversations resolved without a human
lift, p = two_proportion_test(x1=6120, n1=10000,
                              x2=6390, n2=10000)
p_text = "< 0.001" if p < 0.001 else f"= {p:.3f}"
print(f"resolution rate lift: {lift:+.1%}  (p {p_text})")

# Guardrails: must not get worse beyond a set limit
guardrails = {
    "complaints per 1k chats": (4.1, 4.3, +0.5),
    "p95 latency (s)": (3.2, 3.6, +0.5),
    "cost per chat ($)": (0.021, 0.024, +0.005),
}
for name, (a, b, limit) in guardrails.items():
    ok = (b - a) <= limit
    print(f"{name:24} {a} -> {b}  {'OK' if ok else 'FAIL'}")

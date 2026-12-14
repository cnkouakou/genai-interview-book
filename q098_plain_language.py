# Q98: explain a trade-off to a non-technical leader:
# compare options in business terms and remove jargon.
# Runs with plain Python.
import re

JARGON = {"RAG": "searching our documents first",
          "fine-tune": "train the model on our examples",
          "latency": "waiting time",
          "tokens": "usage",
          "hallucination": "made-up answer",
          "p95": "slowest 1 in 20 requests"}

options = [
    ("A: large model", {"monthly cost": "$40,000",
                        "correct answers": "94%",
                        "waiting time": "4 seconds",
                        "ready in": "2 weeks"}),
    ("B: small model + routing", {"monthly cost": "$9,000",
                                  "correct answers": "92%",
                                  "waiting time": "1.5 seconds",
                                  "ready in": "6 weeks"}),
]

for name, facts in options:
    print(name)
    for k, v in facts.items():
        print(f"   {k:16} {v}")

draft = ("Option B uses RAG and routing to cut tokens; p95 "
         "latency drops and hallucination stays low.")
found = [j for j in JARGON if re.search(re.escape(j), draft,
                                        re.I)]
print("\njargon to replace:")
for j in found:
    print(f"   {j!r} -> {JARGON[j]!r}")

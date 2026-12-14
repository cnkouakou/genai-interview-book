# Q88: split a contract into clauses and check them
# against a playbook. Every finding cites its clause.
# Runs with plain Python. In production a model would
# classify clauses; rules keep this demo offline.
import re

CONTRACT = """
1. Term. This agreement lasts 3 years and renews
automatically for 1-year periods.
2. Liability. Supplier liability is unlimited.
3. Data. Supplier may store Customer data in any country.
4. Termination. Either party may terminate with 30 days
notice.
"""

PLAYBOOK = [
    ("liability cap", r"liabilit", r"\b(cap|limited to)\b",
     "Liability must be capped."),
    ("data location", r"\bdata\b", r"\b(United States|EU)\b",
     "Data must stay in approved regions."),
    ("auto-renewal", r"renew", r"\bnotice\b",
     "Auto-renewal needs a notice period."),
]
REQUIRED = ["audit", "confidential"]

clauses = re.findall(r"(\d+)\.\s+(\w+)\.\s+(.*?)(?=\n\d+\.|\Z)",
                     CONTRACT, re.S)
for num, title, text in clauses:
    text = " ".join(text.split())
    for name, topic, ok, rule in PLAYBOOK:
        if re.search(topic, text, re.I) and \
                not re.search(ok, text, re.I):
            print(f"Clause {num} ({title}): {rule}")
full = CONTRACT.lower()
for word in REQUIRED:
    if word not in full:
        print(f"Missing clause: no '{word}' terms found")

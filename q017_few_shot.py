# Q17: choose few-shot examples that help, not hurt.
# Runs with plain Python.
import random

EXAMPLES = [
    ("My card was charged twice", "billing"),
    ("I was billed for a fee I did not expect", "billing"),
    ("Refund for a double payment", "billing"),
    ("I cannot log in to the app", "access"),
    ("Password reset email never arrived", "access"),
    ("My account is locked", "access"),
    ("Is there a branch near me?", "other"),
    ("What are your opening hours?", "other"),
]

def overlap(a, b):
    a, b = set(a.lower().split()), set(b.lower().split())
    return len(a & b) / len(a | b)

def pick_examples(query, per_label=1):
    # Take the closest example from EACH label, so the
    # prompt stays balanced and does not push one answer.
    chosen = []
    for label in sorted({lab for _, lab in EXAMPLES}):
        pool = [e for e in EXAMPLES if e[1] == label]
        pool.sort(key=lambda e: overlap(query, e[0]),
                  reverse=True)
        chosen += pool[:per_label]
    random.Random(0).shuffle(chosen)   # no fixed order
    return chosen

def build_prompt(query):
    lines = ["Label each message as billing, access "
             "or other.", ""]
    for text, label in pick_examples(query):
        lines += [f"Message: {text}", f"Label: {label}", ""]
    lines += [f"Message: {query}", "Label:"]
    return "\n".join(lines)

print(build_prompt("I was charged a late fee by mistake"))

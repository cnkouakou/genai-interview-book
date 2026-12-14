# Q74: route easy requests to a small model, escalate
# when the small model's answer fails a check.
# Runs with plain Python; the models are fakes.
import json

HARD = ("compare", "explain why", "dispute", "step by step",
        "complaint", "legal")
PRICE = {"small": 0.0004, "large": 0.006}   # per request

def small_model(q):
    if "fee" in q:
        return ('{"answer": "The fee is $95.", '
                '"confident": true}')
    return '{"answer": "Not sure", "confident": false}'

def large_model(q):
    return '{"answer": "Detailed answer.", "confident": true}'

def valid(raw):
    try:
        out = json.loads(raw)
        return out["confident"] and len(out["answer"]) > 10
    except (ValueError, KeyError):
        return False

def route(q):
    if any(h in q.lower() for h in HARD):
        return "large", large_model(q), PRICE["large"]
    raw = small_model(q)
    if valid(raw):
        return "small", raw, PRICE["small"]
    # Escalate: pay for both calls, but stay correct
    return ("small->large", large_model(q),
            PRICE["small"] + PRICE["large"])

questions = ["What is the gold card fee?",
             "Compare the gold and platinum cards",
             "Can I add a joint owner?",
             "What is the annual fee on classic?"]
total = 0
for q in questions:
    path, _, c = route(q)
    total += c
    print(f"{path:13} {q}")
avg_all_large = PRICE["large"]
print(f"avg cost ${total / len(questions):.4f} vs "
      f"${avg_all_large:.4f} all-large")

# Q35: recall@k and MRR for a retrieval evaluation set.
# Runs with plain Python.
import json

# In practice, keep one JSON object per line in a .jsonl
# file: the question, the IDs of the chunks that answer
# it, and what the retriever returned, in order.
ROWS = [
    {"q": "Gold card fee?", "relevant": ["fees-1"],
     "retrieved": ["fees-1", "fees-2", "travel-4"]},
    {"q": "Dispute deadline?", "relevant": ["disp-2"],
     "retrieved": ["disp-1", "fees-2", "disp-2"]},
    {"q": "Lost card abroad?", "relevant": ["travel-4"],
     "retrieved": ["fees-1", "hours-1", "fees-2"]},
    {"q": "Points expiry?", "relevant": ["rew-3", "rew-4"],
     "retrieved": ["rew-4", "rew-1", "rew-3"]},
]

def load_jsonl(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]

def recall_at_k(row, k):
    found = set(row["retrieved"][:k]) & set(row["relevant"])
    return len(found) / len(row["relevant"])

def reciprocal_rank(row):
    for rank, doc in enumerate(row["retrieved"], start=1):
        if doc in row["relevant"]:
            return 1 / rank
    return 0.0

rows = ROWS   # or: load_jsonl("retrieval_eval.jsonl")
for k in (1, 3):
    r = sum(recall_at_k(x, k) for x in rows) / len(rows)
    print(f"recall@{k}: {r:.2f}")
mrr = sum(reciprocal_rank(x) for x in rows) / len(rows)
print(f"MRR:      {mrr:.2f}")
misses = [x["q"] for x in rows if reciprocal_rank(x) == 0]
print("missed:  ", misses)   # read these first

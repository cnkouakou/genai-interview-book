# Q63: build an evaluation set from real traffic:
# stratify by topic, over-sample failures, mask PII.
# Runs with plain Python.
import json
import random
import re
from collections import defaultdict

random.seed(0)
TOPICS = ["billing", "access", "cards", "loans"]
logs = [{"id": i, "topic": random.choice(TOPICS),
         "question": f"question {i} from ana{i}@mail.com",
         "feedback": random.choice(["up", "up", "up", "down",
                                    None])}
        for i in range(2000)]

def mask(text):
    return re.sub(r"\S+@\S+", "[EMAIL]", text)

def sample(logs, per_topic=10, down_share=0.5):
    by_topic = defaultdict(list)
    for row in logs:
        by_topic[row["topic"]].append(row)
    chosen = []
    for topic, rows in by_topic.items():
        bad = [r for r in rows if r["feedback"] == "down"]
        other = [r for r in rows if r["feedback"] != "down"]
        n_bad = int(per_topic * down_share)
        chosen += random.sample(bad, n_bad)
        chosen += random.sample(other, per_topic - n_bad)
    return chosen

eval_set = [{"id": r["id"], "topic": r["topic"],
             "question": mask(r["question"]),
             "expected": None,         # filled by experts
             "source_feedback": r["feedback"]}
            for r in sample(logs)]

print(f"{len(eval_set)} cases from {len(logs)} logs")
print(json.dumps(eval_set[0]))

# Q58: turn raw support chats into a clean fine-tuning
# set: filter, redact, deduplicate, split by customer.
# Runs with plain Python.
import hashlib
import json
import random
import re

RAW = [
    {"customer": "c1", "q": "How do I reset my PIN?",
     "a": "Open the app, go to Card, then Reset PIN.",
     "rating": 5},
    {"customer": "c1", "q": "how do i reset my pin",
     "a": "Open the app, go to Card, then Reset PIN.",
     "rating": 5},                                # duplicate
    {"customer": "c2", "q": "My email is ana@mail.com, "
     "change my address", "a": "Done, Ana. I updated it.",
     "rating": 4},
    {"customer": "c3", "q": "Card blocked?",
     "a": "idk", "rating": 1},                    # low quality
    {"customer": "c4", "q": "What is the wire cut-off time?",
     "a": "Wires sent before 5 p.m. ET go out the same day.",
     "rating": 5},
]

def redact(text):
    # Patterns catch emails and card numbers. Names need
    # an entity detector (note "Ana" below survives).
    text = re.sub(r"\S+@\S+\.\w+", "[EMAIL]", text)
    return re.sub(r"\b\d{12,19}\b", "[CARD]", text)

def key(q):
    norm = re.sub(r"[^a-z0-9 ]", "", q.lower()).strip()
    return hashlib.md5(norm.encode()).hexdigest()

clean, seen = [], set()
for row in RAW:
    if row["rating"] < 4 or len(row["a"].split()) < 3:
        continue                                  # quality
    if key(row["q"]) in seen:
        continue                                  # dedupe
    seen.add(key(row["q"]))
    clean.append({"customer": row["customer"], "messages": [
        {"role": "user", "content": redact(row["q"])},
        {"role": "assistant", "content": redact(row["a"])}]})

# Split by CUSTOMER, so no one appears in both sets
customers = sorted({r["customer"] for r in clean})
random.Random(0).shuffle(customers)
test_ids = set(customers[: max(1, len(customers) // 5)])
train = [r for r in clean if r["customer"] not in test_ids]
test = [r for r in clean if r["customer"] in test_ids]

print(f"raw {len(RAW)} -> clean {len(clean)}: "
      f"train {len(train)}, test {len(test)}")
print(json.dumps(train[0]["messages"]))

# Q84: turn thumbs-down feedback into a ranked fix list
# and new evaluation cases. Runs with plain Python.
from collections import Counter

feedback = [
    {"id": 1, "topic": "fees", "vote": "down",
     "reason": "wrong", "comment": "fee is $99 not $95"},
    {"id": 2, "topic": "fees", "vote": "down",
     "reason": "wrong", "comment": "old fee again"},
    {"id": 3, "topic": "disputes", "vote": "down",
     "reason": "too long", "comment": ""},
    {"id": 4, "topic": "fees", "vote": "up",
     "reason": None, "comment": ""},
    {"id": 5, "topic": "access", "vote": "down",
     "reason": "unhelpful", "comment": "just said contact us"},
    {"id": 6, "topic": "fees", "vote": "down",
     "reason": "wrong", "comment": "says $95"},
    {"id": 7, "topic": "disputes", "vote": "up",
     "reason": None, "comment": ""},
]

down = [f for f in feedback if f["vote"] == "down"]
print(f"{len(down)} of {len(feedback)} votes are thumbs-down")
groups = Counter((f["topic"], f["reason"]) for f in down)
print("top problems:")
for (topic, reason), n in groups.most_common(3):
    print(f"  {n}x {topic} / {reason}")

# The top group becomes new evaluation cases, so the fix
# can be measured and can never silently come back.
topic, reason = groups.most_common(1)[0][0]
new_cases = [{"from_feedback": f["id"],
              "question": f"<question from log {f['id']}>",
              "must_contain": "$99"}
             for f in down
             if (f["topic"], f["reason"]) == (topic, reason)]
print(f"{len(new_cases)} new eval cases for {topic}/{reason}")

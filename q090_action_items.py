# Q90: check extracted action items before posting them.
# Setup:  pip install pydantic
from datetime import date
from pydantic import BaseModel, ValidationError

class Action(BaseModel):
    owner: str
    task: str
    due: date | None = None
    quote: str            # the transcript line it came from

ATTENDEES = {"Ana", "Kwame", "Lena"}
TRANSCRIPT = """\
Ana: Kwame, can you send the vendor list by Friday?
Kwame: Sure, I'll send it by Friday.
Lena: I'll draft the budget memo next week."""

# What a model returned (fixed here for the demo)
extracted = [
    {"owner": "Kwame", "task": "Send the vendor list",
     "due": "2026-12-18",
     "quote": "I'll send it by Friday."},
    {"owner": "Lena", "task": "Draft the budget memo",
     "due": None,
     "quote": "I'll draft the budget memo next week."},
    {"owner": "Marc", "task": "Book the venue",
     "due": "2026-12-20", "quote": "Marc will book it."},
]

for raw in extracted:
    try:
        a = Action(**raw)
    except ValidationError as e:
        print("INVALID:", e.errors()[0]["msg"])
        continue
    problems = []
    if a.owner not in ATTENDEES:
        problems.append("owner was not in the meeting")
    if a.quote not in TRANSCRIPT:
        problems.append("quote not found in transcript")
    status = "; ".join(problems) or "ok"
    print(f"{a.owner:6} {a.task:25} {status}")

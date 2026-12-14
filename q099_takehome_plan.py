# Q99: plan a 48-hour take-home so the parts reviewers
# care about (evaluation, README, trade-offs) get time.
# Runs with plain Python.

HOURS = 16        # real working hours in 48 hours

plan = [
    ("Read brief, write questions and assumptions", 1.0),
    ("Smallest end-to-end version that works", 4.0),
    ("Evaluation set and a metrics script", 3.0),
    ("Improve the weakest part, measured", 3.0),
    ("Tests and error handling", 1.5),
    ("README: setup, design, results, trade-offs", 2.0),
    ("Buffer for problems", 1.5),
]

total = sum(h for _, h in plan)
start = 0.0
for task, h in plan:
    print(f"{start:5.1f}-{start + h:5.1f} h  {task}")
    start += h
print(f"planned {total} h of {HOURS} h")

share = {k: h / total for k, h in plan}
eval_and_docs = (share["Evaluation set and a metrics script"]
                 + share["README: setup, design, results, "
                         "trade-offs"])
print(f"time on evaluation + README: {eval_and_docs:.0%}")

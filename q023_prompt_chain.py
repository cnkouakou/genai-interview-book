# Q23: one big prompt vs. a chain of small steps.
# Runs with plain Python; each step is a fake model call
# that you would replace with a real one.
import json

def step_extract(email):
    # Step 1: pull out facts as JSON (easy to check)
    return {"customer": "J. Diallo", "order": "A-1042",
            "problem": "arrived broken"}

def step_validate(facts):
    # Step 2: plain code, no model needed
    missing = [k for k in ("customer", "order", "problem")
               if not facts.get(k)]
    if missing:
        raise ValueError(f"missing fields: {missing}")
    return facts

def step_draft(facts):
    # Step 3: write the reply from checked facts only
    return (f"Dear {facts['customer']}, we are sorry that "
            f"order {facts['order']} {facts['problem']}. "
            "A replacement is on its way.")

def run_chain(email):
    trace = {}
    trace["facts"] = step_extract(email)
    trace["checked"] = step_validate(trace["facts"])
    trace["reply"] = step_draft(trace["checked"])
    return trace

email = "Hi, order A-1042 arrived broken. -- J. Diallo"
trace = run_chain(email)
# Every step can be logged, tested and fixed on its own.
print(json.dumps(trace, indent=2))

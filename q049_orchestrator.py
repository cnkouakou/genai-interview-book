# Q49: an orchestrator hands work to specialist agents,
# passing a clear handoff note. Runs with plain Python.
from dataclasses import dataclass, field

@dataclass
class Handoff:
    goal: str
    facts: dict = field(default_factory=dict)
    done: list = field(default_factory=list)

def billing_agent(h):
    h.facts["disputed_amount"] = 42.10
    h.done.append("billing: found the duplicate charge")
    return h

def disputes_agent(h):
    amount = h.facts["disputed_amount"]
    h.done.append(f"disputes: opened case for ${amount:.2f}")
    return h

def comms_agent(h):
    h.done.append("comms: drafted reply to customer")
    return h

SPECIALISTS = {"billing": billing_agent,
               "disputes": disputes_agent,
               "comms": comms_agent}

def orchestrator(goal):
    # A model would choose the plan; fixed for the demo.
    plan = ["billing", "disputes", "comms"]
    h = Handoff(goal=goal)
    for name in plan:
        h = SPECIALISTS[name](h)   # each sees only Handoff
    return h

result = orchestrator("Customer says they were charged "
                      "twice for one purchase.")
for line in result.done:
    print(line)

# Q52: two agent styles on the same task.
# Runs with plain Python; "model" steps are fixed fakes.

FLIGHTS = {"AF-701": "delayed 3 hours", "BA-12": "on time"}

def tool(name, flight):
    if name == "flight":
        return f"{flight} {FLIGHTS[flight]}"
    if name == "policy":
        return "Delays over 2 hours: free rebooking"
    return f"Rebooked {flight} on the next flight"

def plan_then_execute(flight):
    # 1. One model call writes the whole plan up front
    plan = ["flight", "policy", "rebook"]
    # 2. Code runs every step; no model calls in between
    return [tool(step, flight) for step in plan]

def react(flight, max_steps=5):
    # The model looks at each result before choosing the
    # next step, so it can change course.
    results, step = [], "flight"
    for _ in range(max_steps):
        out = tool(step, flight)
        results.append(out)
        if step == "flight":
            step = "policy" if "delayed" in out else None
        elif step == "policy":
            step = "rebook" if "free" in out else None
        else:
            step = None
        if step is None:
            break
    return results

for flight in ("AF-701", "BA-12"):
    print(f"\n{flight}")
    print("  plan: ", plan_then_execute(flight))
    print("  react:", react(flight))
# For BA-12 the fixed plan still rebooks a flight that is
# on time. React stops after the first result. A good
# plan-then-execute design re-plans when a step fails.

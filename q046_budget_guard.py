# Q46: stop runaway agents with hard limits.
# Runs with plain Python.
import json
import time

class BudgetExceeded(Exception):
    pass

class Guard:
    def __init__(self, max_steps=8, max_cost=0.50,
                 max_seconds=60, max_repeats=2):
        self.max_steps, self.max_cost = max_steps, max_cost
        self.max_seconds = max_seconds
        self.max_repeats = max_repeats
        self.steps, self.cost = 0, 0.0
        self.start = time.monotonic()
        self.seen = {}

    def check(self, tool, args, step_cost):
        self.steps += 1
        self.cost += step_cost
        key = tool + json.dumps(args, sort_keys=True)
        self.seen[key] = self.seen.get(key, 0) + 1
        if self.steps > self.max_steps:
            raise BudgetExceeded("too many steps")
        if self.cost > self.max_cost:
            raise BudgetExceeded(f"cost ${self.cost:.2f}")
        if time.monotonic() - self.start > self.max_seconds:
            raise BudgetExceeded("time limit")
        if self.seen[key] > self.max_repeats:
            raise BudgetExceeded(f"repeating {tool}{args}")

guard = Guard()
# A stuck agent that keeps searching for the same thing
try:
    for i in range(20):
        guard.check("search", {"q": "refund policy"}, 0.02)
        print(f"step {i + 1}: search ok")
except BudgetExceeded as err:
    print("STOPPED:", err)
    # Then: return a partial answer or hand off to a human

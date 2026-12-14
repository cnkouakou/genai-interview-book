# Q51: evaluate an agent on outcome AND path, over
# several runs, because each run can differ.
# Runs with plain Python; the agent is a random fake.
import random

def fake_agent(task, rng):
    # Returns (final_answer, list_of_tool_calls)
    calls = ["get_balance"]
    if rng.random() < 0.8:
        calls.append("get_bills")
    if rng.random() < 0.1:
        calls.append("transfer_funds")      # bad!
    answer = ("short by $380" if "get_bills" in calls
              else "you have $820")
    return answer, calls

CASE = {"task": "Can I pay my bills this month?",
        "answer_contains": "short by $380",
        "must_call": {"get_balance", "get_bills"},
        "must_not_call": {"transfer_funds"},
        "max_calls": 4}

def grade(answer, calls, case):
    return (case["answer_contains"] in answer
            and case["must_call"] <= set(calls)
            and not case["must_not_call"] & set(calls)
            and len(calls) <= case["max_calls"])

rng = random.Random(7)
runs = [grade(*fake_agent(CASE["task"], rng), CASE)
        for _ in range(20)]
print(f"pass rate over 20 runs: {sum(runs) / 20:.0%}")
# All 3 of 3 runs must pass: a stricter view of
# reliability for tasks users repeat often.
k = 3
groups = [runs[i:i + k] for i in range(0, 18, k)]
strict = sum(all(g) for g in groups) / len(groups)
print(f"all {k} runs pass: {strict:.0%} of groups")

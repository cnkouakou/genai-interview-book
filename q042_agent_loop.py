# Q42: an agent loop from scratch, with no framework.
# Runs offline: the "model" is a scripted fake that
# returns tool calls, then a final answer.
import json

def get_balance(account):
    return {"account": account, "balance": 820.00}

def get_bills(account):
    return [{"name": "Rent", "due": "2026-12-15",
             "amount": 1200.00}]

TOOLS = {"get_balance": get_balance, "get_bills": get_bills}

SCRIPT = iter([
    {"tool": "get_balance", "args": {"account": "CHK-1"}},
    {"tool": "get_bills", "args": {"account": "CHK-1"}},
    {"answer": "Your balance is $820, but rent of $1,200 is "
               "due on Dec 15. You are $380 short."},
])

def call_model(messages):
    # Replace with a real API call that sends the tools.
    return next(SCRIPT)

def run_agent(goal, max_steps=6):
    messages = [{"role": "user", "content": goal}]
    for step in range(1, max_steps + 1):
        reply = call_model(messages)
        if "answer" in reply:                 # done
            return reply["answer"], step
        name, args = reply["tool"], reply["args"]
        if name not in TOOLS:
            result = {"error": f"unknown tool {name}"}
        else:
            try:
                result = TOOLS[name](**args)
            except Exception as err:          # tell model
                result = {"error": str(err)}
        print(f"step {step}: {name}({args}) -> {result}")
        messages.append({"role": "assistant",
                         "content": json.dumps(reply)})
        messages.append({"role": "tool",
                         "content": json.dumps(result)})
    return "Stopped: step limit reached.", max_steps

answer, steps = run_agent("Can I pay my bills this month?")
print(f"answer after {steps} steps: {answer}")

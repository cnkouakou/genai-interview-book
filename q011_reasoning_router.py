# Q11: is a reasoning model worth it? Compare the cost of
# a fast model and a reasoning model on one request.
# Example prices (USD per million tokens); use your own.
FAST = {"in": 0.15, "out": 0.60}
REASONING = {"in": 1.10, "out": 4.40}

def cost(price, n_in, n_out, n_thinking=0):
    # Hidden "thinking" tokens are billed as output
    return (n_in * price["in"]
            + (n_out + n_thinking) * price["out"]) / 1e6

n_in, n_out = 1_500, 300
fast = cost(FAST, n_in, n_out)
slow = cost(REASONING, n_in, n_out, n_thinking=4_000)
print(f"fast model:      ${fast:.5f} per request")
print(f"reasoning model: ${slow:.5f} per request "
      f"({slow / fast:.0f}x)")

# A simple router: only hard tasks go to the
# reasoning model.
HARD_SIGNALS = ("prove", "plan", "step by step",
                "calculate", "debug", "compare")

def pick_model(task):
    hard = any(s in task.lower() for s in HARD_SIGNALS)
    return "reasoning" if hard else "fast"

for task in ["Translate 'thank you' to French",
             "Debug why this SQL query double-counts",
             "Plan a migration from REST to gRPC"]:
    print(f"{pick_model(task):9} <- {task}")

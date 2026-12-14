# Q3: estimate the cost of a request before sending it.
# Setup:  pip install tiktoken
import tiktoken

# Example prices in USD per million tokens.
# Replace with your provider's current price list.
PRICES = {
    "small-model": {"input": 0.15, "output": 0.60},
    "large-model": {"input": 2.50, "output": 10.00},
}

enc = tiktoken.get_encoding("o200k_base")

def count_tokens(messages):
    # About 4 extra tokens per message for role markers
    return sum(len(enc.encode(m["content"])) + 4
               for m in messages)

def estimate_cost(messages, model, max_output_tokens):
    price = PRICES[model]
    n_in = count_tokens(messages)
    worst = (n_in * price["input"]
             + max_output_tokens * price["output"]) / 1e6
    return n_in, worst

messages = [
    {"role": "system", "content": "You are a support agent."},
    {"role": "user", "content": "Summarize this ticket: "
                                + "The app crashes. " * 200},
]

for model in PRICES:
    n_in, cost = estimate_cost(messages, model, 500)
    per_million_calls = cost * 1_000_000
    print(f"{model}: {n_in} input tokens, "
          f"max ${cost:.5f} per call, "
          f"${per_million_calls:,.0f} per million calls")

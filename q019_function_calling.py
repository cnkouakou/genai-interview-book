# Q19: define tools, then run the call the model chooses.
# Runs with plain Python. The tool format follows the
# common OpenAI-style "tools" schema.
import json

TOOLS = [
    {"type": "function", "function": {
        "name": "get_balance",
        "description": "Get the current balance of ONE "
                       "account. Use for balance questions.",
        "parameters": {
            "type": "object",
            "properties": {"account_id": {"type": "string"}},
            "required": ["account_id"]}}},
    {"type": "function", "function": {
        "name": "list_transactions",
        "description": "List recent transactions. Use when "
                       "the user asks what they spent.",
        "parameters": {
            "type": "object",
            "properties": {
                "account_id": {"type": "string"},
                "days": {"type": "integer", "minimum": 1,
                         "maximum": 90}},
            "required": ["account_id", "days"]}}},
]

def get_balance(account_id):
    return {"account_id": account_id, "balance": 1250.40}

def list_transactions(account_id, days):
    return [{"date": "2026-12-01", "amount": -42.10}]

REGISTRY = {"get_balance": get_balance,
            "list_transactions": list_transactions}

# What a model returns when it decides to use a tool.
# A real API would return this after you send TOOLS.
model_reply = {"tool_calls": [{"function": {
    "name": "list_transactions",
    "arguments": '{"account_id": "CHK-001", "days": 7}'}}]}

for call in model_reply["tool_calls"]:
    name = call["function"]["name"]
    if name not in REGISTRY:           # never trust blindly
        raise ValueError(f"Unknown tool: {name}")
    args = json.loads(call["function"]["arguments"])
    result = REGISTRY[name](**args)
    print(f"{name}({args}) -> {result}")
    # Next: send the result back to the model as a
    # "tool" message so it can write the final answer.

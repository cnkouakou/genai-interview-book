# Q41: many "agent" ideas are really workflows: fixed
# steps in code, with a model used only where judgment
# is needed. Runs with plain Python.

def classify(message):
    # One model call in real life. Fixed here for the demo.
    text = message.lower()
    if "password" in text or "log in" in text:
        return "access"
    if "charge" in text or "fee" in text:
        return "billing"
    return "other"

def handle(message, user):
    # The steps are fixed and known in advance, so plain
    # code is cheaper, faster and easier to test.
    category = classify(message)
    if category == "access":
        return f"Reset link sent to {user['email']}."
    if category == "billing":
        return "Ticket opened with the billing team."
    return "Routed to a human agent."

user = {"email": "ana@example.com"}
for msg in ["I forgot my password",
            "Why is there a fee on my card?",
            "Plan a 3-step debt payoff for me"]:
    print(f"{msg!r:40} -> {handle(msg, user)}")
# The last request has open-ended steps. THAT is where
# an agent may be worth its extra cost and risk.

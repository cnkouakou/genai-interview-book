# Q47: risky actions wait for a human; safe ones run.
# Runs with plain Python.
import uuid
from datetime import datetime, timedelta

POLICY = {
    "get_balance": "auto",           # read only
    "send_statement": "auto",        # to the owner only
    "transfer_funds": "approve",     # moves money
    "close_account": "approve",      # hard to undo
    "delete_records": "never",       # not for agents
}

PENDING = {}

def request_action(tool, args, limit=500):
    rule = POLICY.get(tool, "never")    # unknown = deny
    if tool == "transfer_funds" and args["amount"] <= limit:
        rule = "auto"                    # small amounts
    if rule == "never":
        return {"status": "denied", "tool": tool}
    if rule == "auto":
        return {"status": "done", "tool": tool}
    ticket = str(uuid.uuid4())[:8]
    PENDING[ticket] = {
        "tool": tool, "args": args,
        "expires": datetime.now() + timedelta(hours=1)}
    return {"status": "waiting_for_approval",
            "ticket": ticket}

def approve(ticket, reviewer):
    action = PENDING.pop(ticket, None)
    if action is None or datetime.now() > action["expires"]:
        return {"status": "expired"}
    # Re-check the action here: data may have changed
    return {"status": "done", "tool": action["tool"],
            "approved_by": reviewer}

print(request_action("get_balance", {}))
print(request_action("transfer_funds", {"amount": 120}))
r = request_action("transfer_funds", {"amount": 9000})
print(r)
print(approve(r["ticket"], reviewer="ops-lead"))
print(request_action("delete_records", {}))

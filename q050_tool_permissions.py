# Q50: least privilege for agent tools. Every call is
# checked against the USER's rights, not the agent's.
# Runs with plain Python.
import time

TOOL_SCOPES = {"read_account": "accounts:read",
               "transfer": "payments:write"}

USERS = {"u1": {"scopes": {"accounts:read"},
                "accounts": {"CHK-1"}}}

CALLS = {}

def authorize(user_id, tool, args, per_minute=10):
    user = USERS[user_id]
    need = TOOL_SCOPES.get(tool)
    if need is None or need not in user["scopes"]:
        return False, f"missing scope {need}"
    account = args.get("account")
    if account and account not in user["accounts"]:
        return False, "account not owned by user"
    now = time.time()
    recent = [t for t in CALLS.get(user_id, [])
              if now - t < 60]
    if len(recent) >= per_minute:
        return False, "rate limit"
    CALLS[user_id] = recent + [now]
    return True, "ok"

tests = [("read_account", {"account": "CHK-1"}),
         ("read_account", {"account": "CHK-999"}),
         ("transfer", {"account": "CHK-1", "amount": 50})]
for tool, args in tests:
    ok, why = authorize("u1", tool, args)
    print(f"{tool}({args}): {'ALLOW' if ok else 'DENY'} "
          f"- {why}")

# Q53: a pre-tool hook for a coding assistant. The
# assistant runs this script before a shell command and
# passes the call as JSON on stdin. Exit code 0 allows
# it; a non-zero code (often 2) blocks it.
# Field names and wiring differ between assistants:
# check your tool's hook documentation.
import json
import re
import sys

BLOCK = [
    (r"\brm\s+-rf\s+(/|~|\.)(\s|$)", "deletes a whole tree"),
    (r"git\s+push\s+.*--force", "force push"),
    (r"\b(curl|wget)\b.*\|\s*(sh|bash)", "pipe to shell"),
    (r"(AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY)",
     "looks like a secret"),
    (r"\.env\b", "touches a secrets file"),
]

def check(command):
    for pattern, reason in BLOCK:
        if re.search(pattern, command):
            return reason
    return None

if __name__ == "__main__":
    call = json.load(sys.stdin)
    command = call.get("tool_input", {}).get("command", "")
    reason = check(command)
    if reason:
        print(f"Blocked: {reason}", file=sys.stderr)
        sys.exit(2)
    sys.exit(0)

# Try it:
# echo '{"tool_input": {"command": "rm -rf /"}}' \
#   | python q053_pre_tool_hook.py; echo $?

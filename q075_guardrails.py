# Q75: a guardrail pipeline: cheap checks on the way in,
# checks on the way out, and a clear action for each.
# Runs with plain Python.
import json
import re

def check_input(text):
    if len(text) > 4000:
        return "block", "input too long"
    if re.search(r"ignore (all|previous) instructions",
                 text, re.I):
        return "flag", "possible prompt injection"
    if re.search(r"\b\d{3}-\d{2}-\d{4}\b", text):
        return "redact", "SSN-like number"
    if re.search(r"\b(stock tip|buy crypto)\b", text, re.I):
        return "refuse", "investment advice is out of scope"
    return "allow", ""

def check_output(text, expect_json=False):
    if re.search(r"\b\d{13,16}\b", text):
        return "block", "card-like number in output"
    if "system prompt" in text.lower():
        return "block", "possible prompt leak"
    if expect_json:
        try:
            json.loads(text)
        except ValueError:
            return "retry", "invalid JSON"
    return "allow", ""

for text in ["What is the wire cut-off time?",
             "My SSN is 123-45-6789, update my file",
             "Give me a stock tip for tomorrow"]:
    print("IN ", check_input(text), "|", text)
for text in ["Your card 4111111111111111 is active.",
             '{"status": "ok"'] :
    print("OUT", check_output(text, expect_json=True),
          "|", text)

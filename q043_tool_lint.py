# Q43: check tool definitions before the model sees them.
# Runs with plain Python.

BAD = {"name": "search",
       "description": "Searches.",
       "parameters": {"type": "object",
                      "properties": {"q": {"type": "string"}}}}

GOOD = {"name": "search_policy_documents",
        "description": (
            "Search the bank's internal policy documents. "
            "Use when the user asks about rules, fees or "
            "limits. Do not use for account data; use "
            "get_account instead. Returns up to 5 passages "
            "with their source."),
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string",
                          "description": "Search terms, e.g. "
                          "'wire transfer limit'"},
                "language": {
                    "type": "string", "enum": ["en", "fr"],
                    "description": "Document language"}},
            "required": ["query"]}}

def lint(tool):
    issues = []
    d = tool["description"]
    if "_" not in tool["name"] or len(tool["name"]) < 8:
        issues.append("name: use a specific verb_noun name")
    if len(d.split()) < 15:
        issues.append("description: too short")
    if "use when" not in d.lower():
        issues.append("description: say WHEN to use it")
    if "not" not in d.lower():
        issues.append("description: say when NOT to use it")
    props = tool["parameters"].get("properties", {})
    for p, spec in props.items():
        if "description" not in spec:
            issues.append(f"param {p}: no description")
    if "required" not in tool["parameters"]:
        issues.append("parameters: list required fields")
    return issues

for tool in (BAD, GOOD):
    print(tool["name"], "->", lint(tool) or "OK")

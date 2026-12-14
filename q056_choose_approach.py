# Q56: prompting, RAG or fine-tuning? A decision helper
# that writes down the reasoning. Runs with plain Python.

def recommend(need):
    steps = ["Start with a strong prompt and an eval set."]
    if (need["knowledge_changes_often"]
            or need["needs_citations"]):
        steps.append("Add RAG: the facts live in documents.")
    if (need["fixed_format_or_style"]
            and need["examples"] >= 500):
        steps.append("Fine-tune for format/style; keep "
                     "facts in RAG.")
    if need["high_volume"] and need["examples"] >= 1000:
        steps.append("Consider fine-tuning a SMALL model to "
                     "cut cost and latency.")
    if len(steps) == 1:
        steps.append("Prompting alone may be enough; "
                     "measure first.")
    return steps

SCENARIOS = {
    "Policy Q&A bot": dict(
        knowledge_changes_often=True, needs_citations=True,
        fixed_format_or_style=False, examples=0,
        high_volume=False),
    "Claims form extractor, 2M docs/month": dict(
        knowledge_changes_often=False, needs_citations=False,
        fixed_format_or_style=True, examples=5000,
        high_volume=True),
    "Internal email rewriter": dict(
        knowledge_changes_often=False, needs_citations=False,
        fixed_format_or_style=True, examples=40,
        high_volume=False),
}

for name, need in SCENARIOS.items():
    print(name)
    for step in recommend(need):
        print("  -", step)

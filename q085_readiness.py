# Q85: a production-readiness checklist as code. Each
# item has an owner and evidence; CI fails if any
# required item is missing. Runs with plain Python.
import sys

CHECKLIST = [
    ("quality", "Eval set >= 200 real cases, scores signed off",
     "ml-lead", "eval-report-v7.html"),
    ("quality", "Regression gate in CI", "ml-lead", "ci.yml"),
    ("safety", "Input/output guardrails enabled",
     "sec-eng", "guardrails.yaml"),
    ("safety", "Red-team run, all criticals fixed",
     "sec-eng", "redteam-2026-11.md"),
    ("privacy", "PII redaction in prompts and logs",
     "privacy", None),
    ("ops", "Timeouts, retries and fallback provider",
     "platform", "resilience.md"),
    ("ops", "Dashboards and on-call alerts",
     "platform", "dash-link"),
    ("ops", "Rollback tested in staging", "platform", None),
    ("cost", "Budget and per-user limits", "finance",
     "budget.md"),
    ("users", "Feedback button and escalation to a human",
     "product", "ux-spec.pdf"),
]

missing = [(area, item, owner)
           for area, item, owner, evidence in CHECKLIST
           if not evidence]
for area, item, owner, evidence in CHECKLIST:
    mark = "x" if evidence else " "
    print(f"[{mark}] {area:8} {item}")
if missing:
    print("\nNOT READY:")
    for area, item, owner in missing:
        print(f"  - {item} (owner: {owner})")
sys.exit(1 if missing else 0)

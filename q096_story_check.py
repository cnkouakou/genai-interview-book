# Q96: check your project story before the deep-dive.
# Runs with plain Python. Fill in your own project.
import re

story = {
    "problem": "Support agents spent 6 minutes per ticket "
               "searching 4,000 policy pages.",
    "constraints": "Strict permissions; answers needed "
                   "citations; 3-person team; 4 months.",
    "my_role": "I led retrieval and evaluation; a teammate "
               "built the UI.",
    "decisions": "Chose hybrid search over vector-only "
                 "after recall@5 rose from 71% to 88%; "
                 "kept a small model for rewriting.",
    "results": "Search time fell to 90 seconds; 62% of "
               "agents use it daily.",
    "lessons": "I would build the evaluation set in week "
               "one, not month three.",
}

checks = {
    "has numbers in results":
        bool(re.search(r"\d", story["results"])),
    "names a trade-off or alternative":
        bool(re.search(r"\b(over|instead|rather|vs)\b",
                       story["decisions"])),
    "says what YOU did": "I " in story["my_role"],
    "has a lesson": len(story["lessons"].split()) > 5,
}
for name, ok in checks.items():
    print(f"[{'x' if ok else ' '}] {name}")

words = " ".join(story.values()).split()
i_count = sum(w in ("I", "I'd", "I'm") for w in words)
we_count = sum(w.lower() == "we" for w in words)
print(f"'I' used {i_count} times, 'we' {we_count} times")

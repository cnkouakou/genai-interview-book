# Q97: turn an AI failure into a clear, blameless story.
# Runs with plain Python. Replace with your own incident.

incident = {
    "what": "Our RAG bot quoted a credit-card fee that had "
            "changed two weeks earlier.",
    "impact": "About 300 customers saw the old fee; 12 "
              "complaints; no money lost.",
    "detected": "A spike in thumbs-down on fee questions, "
                "found 3 days later.",
    "cause": "The index sync skipped documents whose file "
             "name had not changed.",
    "my_part": "I wrote the sync job, and I had no test "
               "for updated-in-place files.",
    "fix": "Hash-based sync, a freshness alert, and fee "
           "questions in the regression suite.",
    "learned": "Freshness is a metric to monitor, not a "
               "one-time setup step.",
}

ORDER = ["what", "impact", "detected", "cause", "my_part",
         "fix", "learned"]
BLAME = ("they", "his fault", "her fault", "someone else")

for key in ORDER:
    print(f"{key:9} {incident[key]}")

missing = [k for k in ORDER if not incident.get(k)]
blame = [w for w in BLAME
         if w in " ".join(incident.values()).lower()]
print("\nmissing parts:", missing or "none")
print("blaming words:", blame or "none")

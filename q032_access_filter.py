# Q32: filter by permission BEFORE ranking, so users only
# ever retrieve what they are allowed to see.
# Runs with plain Python.

CHUNKS = [
    {"text": "Executive bonus pool is $4M this year.",
     "groups": {"hr-leaders"}},
    {"text": "Bonus payment date is March 15 for staff.",
     "groups": {"all-staff"}},
    {"text": "Bonus targets for the sales team.",
     "groups": {"sales"}},
]

def score(question, text):
    q = set(question.lower().split())
    return len(q & set(text.lower().split()))

def search(question, user_groups, k=2):
    # Filter first: chunks the user may not see are never
    # ranked, never counted and never sent to the model.
    allowed = [c for c in CHUNKS if c["groups"] & user_groups]
    allowed.sort(key=lambda c: score(question, c["text"]),
                 reverse=True)
    return [c["text"] for c in allowed[:k]]

def search_post_filter(question, user_groups, k=1):
    # The risky way: rank everything, then filter.
    ranked = sorted(CHUNKS, key=lambda c: score(
        question, c["text"]), reverse=True)[:k]
    return [c["text"] for c in ranked
            if c["groups"] & user_groups]

q = "When is the bonus pool payment date?"
print("pre-filter: ", search(q, {"all-staff"}))
print("post-filter:", search_post_filter(q, {"all-staff"}))
# Post-filtering returns nothing here: the top result was
# private, so the user gets an empty answer and the
# private chunk was still processed.

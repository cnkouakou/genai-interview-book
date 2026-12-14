# Q94: track what a learner knows (Bayesian Knowledge
# Tracing) and pick the next exercise.
# Runs with plain Python.

P_LEARN, P_SLIP, P_GUESS = 0.15, 0.10, 0.20

def update(p_known, correct):
    if correct:
        num = p_known * (1 - P_SLIP)
        den = num + (1 - p_known) * P_GUESS
    else:
        num = p_known * P_SLIP
        den = num + (1 - p_known) * (1 - P_GUESS)
    posterior = num / den
    return posterior + (1 - posterior) * P_LEARN

mastery = {"fractions": 0.3, "percentages": 0.3,
           "interest": 0.2}

answers = [("fractions", True), ("fractions", True),
           ("percentages", False), ("percentages", True),
           ("fractions", True)]
for skill, correct in answers:
    mastery[skill] = update(mastery[skill], correct)

for skill, p in mastery.items():
    print(f"{skill:12} {p:.2f}")

# Practise the weakest skill whose prerequisites are met
PREREQ = {"interest": "percentages"}
ready = [s for s in mastery
         if s not in PREREQ or mastery[PREREQ[s]] >= 0.6]
nxt = min((s for s in ready if mastery[s] < 0.95),
          key=mastery.get)
print("next practice:", nxt)

# Q100: pick strong questions for each interviewer.
# Runs with plain Python.
import random

BANK = {
    "engineer": [
        "How do you evaluate a prompt or model change "
        "before it ships?",
        "What does on-call look like for the AI features?",
        "What was the last production incident, and what "
        "changed after it?",
    ],
    "manager": [
        "What would success look like for this role in "
        "six months?",
        "Which AI projects were stopped, and why?",
        "How do engineers here learn as the field changes?",
    ],
    "leader": [
        "Where do you think AI will matter most for the "
        "business in two years?",
        "How do you decide between building and buying "
        "AI tools?",
        "What risks around AI worry you most?",
    ],
}

def pick(role, n=2, seed=0):
    return random.Random(seed).sample(BANK[role], n)

for role in BANK:
    print(f"{role}:")
    for q in pick(role):
        print(f"   - {q}")

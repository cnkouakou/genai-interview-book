# Q62: distillation. A large "teacher" labels unlabeled
# data; a small "student" learns from those labels.
# Setup:  pip install scikit-learn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

def teacher(text):
    # Stands in for a large, expensive LLM call
    t = text.lower()
    if any(w in t for w in ("charge", "fee", "refund")):
        return "billing"
    if any(w in t for w in ("login", "password", "locked")):
        return "access"
    return "other"

unlabeled = [
    "I was charged twice", "refund my annual fee",
    "why this fee", "cannot login", "password not working",
    "account locked again", "branch hours", "open saturday",
    "charge I do not recognize", "locked out of app",
    "where is the nearest atm", "fee on my statement",
] * 5
labels = [teacher(t) for t in unlabeled]      # costly once

vec = TfidfVectorizer().fit(unlabeled)
student = LogisticRegression(max_iter=1000).fit(
    vec.transform(unlabeled), labels)

# Human-labeled test set the student never saw
test = [("double charge on card", "billing"),
        ("my login fails", "access"),
        ("are you open on sunday", "other"),
        ("late fee refund", "billing")]
preds = student.predict(vec.transform([t for t, _ in test]))
agree = sum(p == teacher(t) for p, (t, _) in zip(preds, test))
right = sum(p == y for p, (_, y) in zip(preds, test))
print(f"student agrees with teacher: {agree}/{len(test)}")
print(f"student correct vs humans:   {right}/{len(test)}")
# The student is tiny and runs in microseconds.

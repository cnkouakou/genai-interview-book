# Q22: control length and tone with the prompt, a token
# limit and an automatic check, then retry if needed.
# Runs with plain Python.
import re

STYLE = ("Write in a warm, plain tone. Use at most 3 "
         "sentences and 60 words. No exclamation marks. "
         "Do not start with 'Great question'.")

BANNED = [r"great question", r"!", r"as an ai"]

def check(reply, max_words=60, max_sentences=3):
    problems = []
    words = len(reply.split())
    sentences = len(re.findall(r"[.?!](\s|$)", reply))
    if words > max_words:
        problems.append(f"{words} words (max {max_words})")
    if sentences > max_sentences:
        problems.append(f"{sentences} sentences")
    for p in BANNED:
        if re.search(p, reply, re.I):
            problems.append(f"banned: {p}")
    return problems

# Fake model: too long and too excited, then correct.
REPLIES = iter([
    "Great question! Your card is on its way! " * 6,
    "Your new card was sent on Monday. It should arrive "
    "within 5 business days. You can track it in the app.",
])

def call_model(prompt, max_tokens):
    # max_tokens is a hard stop, not a style rule: it can
    # cut an answer mid-sentence, so set it with headroom.
    return next(REPLIES)

for attempt in (1, 2):
    reply = call_model(STYLE, max_tokens=120)
    problems = check(reply)
    print(f"attempt {attempt}:", problems or "OK")
    if not problems:
        print(reply)
        break

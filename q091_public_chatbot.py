# Q91: language choice, plain-language check and a path
# to a person, for a public-service chatbot.
# Runs with plain Python.
import re

LANG_WORDS = {
    "en": {"the", "is", "my", "how", "do", "i", "apply"},
    "fr": {"le", "la", "est", "mon", "comment", "je", "pour"},
    "es": {"el", "la", "es", "mi", "como", "yo", "para"},
}
HUMAN = {"en": "Talk to a person: call 311.",
         "fr": "Parler \u00e0 une personne : appelez le 311.",
         "es": "Hablar con una persona: llame al 311."}

def detect(text):
    words = set(re.findall(r"[a-z]+", text.lower()))
    scores = {k: len(words & v) for k, v in LANG_WORDS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "en"

def plain_enough(answer, max_avg_words=15):
    sentences = [s for s in re.split(r"[.!?]+", answer)
                 if s.strip()]
    words = sum(len(s.split()) for s in sentences)
    avg = words / len(sentences)
    return avg <= max_avg_words, round(avg, 1)

for q in ["How do I apply for housing help?",
          "Comment je renouvelle mon permis ?",
          "Como pago mi factura de agua?"]:
    lang = detect(q)
    print(f"{lang}: {q}  | always offer: {HUMAN[lang]}")

answer = ("To apply, fill in form H-2 online. You need proof "
          "of income. We answer within 10 days.")
print("plain language:", plain_enough(answer))

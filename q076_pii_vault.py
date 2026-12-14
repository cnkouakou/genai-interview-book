# Q76: replace personal data with placeholders before the
# model or the logs see it; put it back only in the reply
# to the user. Runs with plain Python.
import re

PATTERNS = {
    "EMAIL": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "PHONE": r"\(?\b\d{3}\)?[ -]?\d{3}-\d{4}\b",
    "CARD": r"\b\d(?:[ -]?\d){12,15}\b",
}

def luhn_ok(number):
    digits = [int(d) for d in re.sub(r"\D", "", number)][::-1]
    total = sum(d if i % 2 == 0 else (d * 2 - 9 if d > 4
                else d * 2) for i, d in enumerate(digits))
    return total % 10 == 0

def redact(text):
    vault, n = {}, 0
    def swap(kind):
        def inner(m):
            nonlocal n
            if kind == "CARD" and not luhn_ok(m.group()):
                return m.group()        # not a real card no.
            n += 1
            token = f"<{kind}_{n}>"
            vault[token] = m.group()
            return token
        return inner
    for kind, pattern in PATTERNS.items():
        text = re.sub(pattern, swap(kind), text)
    return text, vault

def restore(text, vault):
    for token, value in vault.items():
        text = text.replace(token, value)
    return text

msg = ("Hi, I'm Ana (ana.diallo@mail.com, 704-555-0182). "
       "Card 4111 1111 1111 1111 was charged twice.")
safe, vault = redact(msg)
print("to model and logs:", safe)
reply = "We emailed <EMAIL_1> about the card dispute."
print("to user:          ", restore(reply, vault))

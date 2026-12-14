# Q8: flag facts in an answer that the source never says.
# Runs with plain Python.
import re

def facts(text):
    # Numbers, dates, money and capitalized names
    pattern = (r"\$?\d[\d,.]*%?"
               r"|\b[A-Z][a-z]+(?:\s[A-Z][a-z]+)*\b")
    return set(re.findall(pattern, text))

def unsupported(answer, sources):
    source_text = " ".join(sources)
    found = facts(answer)
    return sorted(f for f in found if f not in source_text)

sources = [
    "The Gold card has an annual fee of $95. "
    "Foreign transaction fees are 0%.",
]
answer = ("The Gold card costs $95 a year, has no foreign "
          "fees, and earns 3% cash back at Costco.")

missing = unsupported(answer, sources)
if missing:
    print("Possible hallucinations:", missing)
else:
    print("All extracted facts appear in the sources.")

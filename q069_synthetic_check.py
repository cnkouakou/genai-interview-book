# Q69: check synthetic data before you trust it:
# diversity, duplicates and closeness to real data.
# Runs with plain Python.
import re
from itertools import combinations

real = ["my card got declined at the gas station",
        "why did u charge me 2x??",
        "cant log in after the update",
        "wire to mexico still pending since monday",
        "how do i dispute a charge from a hotel"]

synthetic = ["How can I dispute a charge on my card?",
             "How can I dispute a transaction on my card?",
             "How can I dispute a payment on my card?",
             "What should I do if my card is declined?",
             "How can I reset my online banking password?"]

def tokens(t):
    return re.findall(r"[a-z0-9]+", t.lower())

def jaccard(a, b):
    a, b = set(tokens(a)), set(tokens(b))
    return len(a & b) / len(a | b)

near_dupes = sum(jaccard(a, b) > 0.7
                 for a, b in combinations(synthetic, 2))
distinct = len({w for t in synthetic for w in tokens(t)})
avg_len = lambda xs: sum(len(tokens(x)) for x in xs) / len(xs)
starts = {" ".join(tokens(t)[:2]) for t in synthetic}

print(f"near-duplicate pairs: {near_dupes}")
print(f"distinct words: {distinct}")
print(f"avg length real {avg_len(real):.1f} words, "
      f"synthetic {avg_len(synthetic):.1f}")
print(f"different openings: {len(starts)} of {len(synthetic)}")
# Real users write short, messy text with typos.
# Synthetic text is clean and repetitive: a warning sign.

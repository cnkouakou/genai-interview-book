# Q66: three separate scores for one RAG answer.
# Runs with plain Python. The word-overlap "judge" is a
# stand-in; in practice use an LLM judge per claim.
import re

def words(t):
    return set(re.findall(r"[a-z0-9$%]+", t.lower()))

def supported(claim, context):
    c = words(claim)
    return len(c & words(context)) / len(c) >= 0.6

question = "What are the Gold card's fees?"
context = ("The Gold card has a $95 annual fee. Foreign "
           "transaction fees are 0%. Late payments cost $40.")
answer = ("The Gold card has a $95 annual fee. It has no "
          "foreign transaction fees. It includes free "
          "lounge access.")
key_points = ["$95 annual fee", "0% foreign", "$40 late"]

claims = [c for c in re.split(r"(?<=\.)\s+", answer) if c]
faith = sum(supported(c, context) for c in claims) / len(claims)
relevant = sum(bool(words(c) & {"fee", "fees", "$95"})
               for c in claims) / len(claims)
covered = [k for k in key_points
           if words(k) <= words(answer)]
complete = len(covered) / len(key_points)

print(f"faithfulness  {faith:.0%}  (claims backed by context)")
print(f"relevance     {relevant:.0%}  (claims on topic)")
print(f"completeness  {complete:.0%}  (key points covered)")

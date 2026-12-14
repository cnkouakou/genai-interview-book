# Q29: retrieve many candidates fast, then re-rank the top
# few with a slower, more accurate cross-encoder.
# Setup:  pip install sentence-transformers
import time
from sentence_transformers import CrossEncoder

question = "Can I get my money back for a double charge?"

# Candidates from the first, fast stage (in real life:
# the top 20-50 from vector or hybrid search).
candidates = [
    "Double charges are refunded within 5 business days.",
    "You can charge your card in the mobile app.",
    "Refunds for returns go back to the original card.",
    "Money transfers abroad cost $5.",
    "To dispute a duplicate payment, open a dispute.",
]

reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2")

start = time.perf_counter()
scores = reranker.predict([(question, c)
                           for c in candidates])
ms = (time.perf_counter() - start) * 1000

ranked = sorted(zip(scores, candidates), reverse=True)
for score, text in ranked:
    print(f"{score:6.2f}  {text}")
print(f"re-ranked {len(candidates)} in {ms:.0f} ms "
      f"(cost grows with the number of candidates)")

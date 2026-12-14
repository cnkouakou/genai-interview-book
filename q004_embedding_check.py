# Q4: does an embedding model understand YOUR domain?
# Setup:  pip install sentence-transformers
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

# (query, text that SHOULD match, text that should NOT)
triples = [
    ("How do I dispute a card charge?",
     "Steps to file a chargeback on a credit card",
     "How to charge your phone battery faster"),
    ("What is our PTO carry-over limit?",
     "Unused vacation days roll over up to 40 hours",
     "Paid parking is available on level 2"),
    ("Is MFA required for VPN access?",
     "Two-factor login is mandatory for remote access",
     "The VPN team meets every Monday"),
]

wins = 0
for query, good, bad in triples:
    q, g, b = model.encode([query, good, bad])
    s_good = util.cos_sim(q, g).item()
    s_bad = util.cos_sim(q, b).item()
    wins += s_good > s_bad
    print(f"good {s_good:.2f}  bad {s_bad:.2f}  {query}")

print(f"ranked correctly: {wins}/{len(triples)}")

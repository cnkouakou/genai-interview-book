# Q36: rewrite one question into several, retrieve for
# each, and merge the results with RRF.
# Setup:  pip install scikit-learn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DOCS = [
    "Chargebacks must be filed within 60 days.",
    "Disputed transactions are reviewed in 10 days.",
    "Card fees are listed in the fee schedule.",
    "Our branches are open on Saturday mornings.",
]
vec = TfidfVectorizer().fit(DOCS)
m = vec.transform(DOCS)

def search(q, k=3):
    s = cosine_similarity(vec.transform([q]), m)[0]
    top = s.argsort()[::-1][:k]
    return [int(i) for i in top if s[i] > 0.2]

def rewrite(question):
    # A model would write these. Fixed here for the demo.
    return [question,
            "time limit for chargebacks",
            "how long are disputed transactions reviewed"]

def rrf(rankings, k=60):
    fused = {}
    for ranking in rankings:
        for rank, doc in enumerate(ranking, start=1):
            fused[doc] = fused.get(doc, 0) + 1 / (k + rank)
    return sorted(fused, key=fused.get, reverse=True)

question = "someone took money from me, what now?"
single = search(question)
multi = rrf([search(q) for q in rewrite(question)])
print("single query:", [DOCS[i] for i in single] or "none")
print("multi query: ")
for i in multi:
    print("   ", DOCS[i])

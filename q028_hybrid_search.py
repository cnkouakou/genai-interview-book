# Q28: keyword (BM25) + vector search, merged with
# Reciprocal Rank Fusion (RRF).
# Setup:  pip install rank_bm25 sentence-transformers
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer, util

DOCS = [
    "Error code E-4012 means the card was declined.",
    "If a payment fails, check your card is not blocked.",
    "Our branches open at 9 a.m. on weekdays.",
    "A declined card can be caused by a low balance.",
]

bm25 = BM25Okapi([d.lower().split() for d in DOCS])
model = SentenceTransformer("all-MiniLM-L6-v2")
doc_vecs = model.encode(DOCS)

def keyword_rank(q):
    scores = bm25.get_scores(q.lower().split())
    return sorted(range(len(DOCS)), key=lambda i: -scores[i])

def vector_rank(q):
    scores = util.cos_sim(model.encode(q), doc_vecs)[0]
    return sorted(range(len(DOCS)), key=lambda i: -scores[i])

def rrf(rankings, k=60):
    # Each list adds 1 / (k + rank); no score scaling needed
    fused = {}
    for ranking in rankings:
        for rank, doc in enumerate(ranking, start=1):
            fused[doc] = fused.get(doc, 0) + 1 / (k + rank)
    return sorted(fused, key=fused.get, reverse=True)

for q in ["e-4012", "why was my payment refused?"]:
    kw, vc = keyword_rank(q), vector_rank(q)
    hy = rrf([kw, vc])
    print(f"\n{q}")
    for name, r in [("keyword", kw), ("vector", vc),
                    ("hybrid", hy)]:
        print(f"  {name:8} top: {DOCS[r[0]]}")

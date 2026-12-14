# Q73: a semantic cache that is safe to use: scoped by
# tenant and prompt version, with a strict threshold,
# a time limit, and no caching of personal questions.
# Setup:  pip install scikit-learn
import re
import time
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class SemanticCache:
    def __init__(self, threshold=0.85, ttl_seconds=86400):
        self.threshold, self.ttl = threshold, ttl_seconds
        self.items = []    # (scope, question, answer, time)
        self.vec = TfidfVectorizer()

    PERSONAL = r"\b(my|me|mine|i)\b"

    def cacheable(self, question):
        return not re.search(self.PERSONAL, question, re.I)

    def get(self, scope, question):
        now = time.time()
        pool = [i for i in self.items if i[0] == scope
                and now - i[3] < self.ttl]
        if not pool or not self.cacheable(question):
            return None
        texts = [i[1] for i in pool] + [question]
        m = self.vec.fit_transform(texts)
        sims = cosine_similarity(m[-1], m[:-1])[0]
        best = sims.argmax()
        return pool[best][2] if sims[best] >= self.threshold \
            else None

    def put(self, scope, question, answer):
        if self.cacheable(question):
            self.items.append((scope, question, answer,
                               time.time()))

cache = SemanticCache()
scope = ("tenant-1", "faq-prompt@v4")   # never mix scopes
cache.put(scope, "What are the branch opening hours?",
          "Branches open 9 a.m. to 5 p.m., Monday to Friday.")

for q in ["what are the branch opening hours",
          "What are the branch closing hours?",
          "What is my account balance?"]:
    hit = cache.get(scope, q)
    print(f"{q!r:40} -> {'HIT' if hit else 'miss'}")

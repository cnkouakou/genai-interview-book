# Q34: is the right policy document retrieved at all?
# Measure recall@k before you touch the prompt.
# Runs with plain Python. The keyword retriever stands in
# for your real search; any object with a .search(query,
# top_k) method that returns documents with an .id works.
import re
from collections import namedtuple

Doc = namedtuple("Doc", ["id", "text"])

POLICIES = [
    Doc("travel-2024", "Travel policy 2024: economy class "
        "for flights under 6 hours. Hotel limit $180."),
    Doc("travel-2026", "Travel policy 2026: economy class "
        "for flights under 8 hours. Hotel limit $220."),
    Doc("expenses", "Expense claims must be filed within "
        "30 days with receipts for items over $25."),
    Doc("remote-work", "Employees may work remotely up to "
        "3 days a week with manager approval."),
    Doc("devices", "Lost laptops or phones must be reported "
        "to IT security within 24 hours."),
]

class KeywordRetriever:
    def __init__(self, docs):
        self.docs = docs

    @staticmethod
    def words(text):
        return set(re.findall(r"[a-z0-9$]+", text.lower()))

    def search(self, query, top_k=5):
        q = self.words(query)
        def score(doc):
            return len(q & self.words(doc.text))
        return sorted(self.docs, key=score,
                      reverse=True)[:top_k]

# Real questions, each with the document that answers it
eval_set = [
    ("What is the hotel limit under the 2026 travel policy?",
     "travel-2026"),
    ("How many days do I have to file an expense claim?",
     "expenses"),
    ("Can I work from home on Fridays?", "remote-work"),
    ("I lost my company phone, who do I tell?", "devices"),
    ("Can I fly business class on a 7-hour flight?",
     "travel-2026"),
]

def recall_at_k(eval_set, retriever, k=5):
    """eval_set: list of (question, correct_doc_id) pairs."""
    hits = 0
    for question, correct_id in eval_set:
        results = retriever.search(question, top_k=k)
        if correct_id in [doc.id for doc in results]:
            hits += 1
    return hits / len(eval_set)

retriever = KeywordRetriever(POLICIES)
for k in (1, 3):
    r = recall_at_k(eval_set, retriever, k)
    print(f"recall@{k} = {r:.0%}")

# Read the misses at k=1: they show WHY retrieval fails
for question, correct_id in eval_set:
    top = retriever.search(question, top_k=1)[0].id
    if top != correct_id:
        print(f"MISS  {question!r}\n"
              f"      expected {correct_id}, got {top}")

# Low recall: the problem is retrieval (chunking, search
# type, old versions in the index).
# High recall but wrong answers: the problem is generation.

# Q26: a whole RAG pipeline in one file, with the output
# of every stage printed so you can see where it fails.
# Setup:  pip install scikit-learn
# TF-IDF stands in for an embedding model so this runs
# offline; swap in real embeddings (Question 4).
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DOCS = {
    "cards.md": "The Gold card has a $95 annual fee. "
                "Foreign transaction fees are 0%. "
                "The Classic card has no annual fee.",
    "travel.md": "Report a lost card abroad by calling the "
                 "number on the back of the card. A new "
                 "card arrives in 3 to 5 business days.",
}

# 1. Ingest and 2. chunk (one sentence per chunk here)
chunks = [(doc, s.strip().rstrip(".") + ".")
          for doc, text in DOCS.items()
          for s in text.split(". ") if s.strip()]

# 3. Embed and 4. index
vec = TfidfVectorizer().fit([c[1] for c in chunks])
matrix = vec.transform([c[1] for c in chunks])

def retrieve(question, k=2):
    # 5. Retrieve the k closest chunks
    scores = cosine_similarity(vec.transform([question]),
                               matrix)[0]
    top = scores.argsort()[::-1][:k]
    return [(chunks[i], round(float(scores[i]), 2))
            for i in top]

def build_prompt(question, hits):
    # 6. Augment: put the chunks into the prompt
    context = "\n".join(f"[{i + 1}] ({doc}) {text}"
                        for i, ((doc, text), _)
                        in enumerate(hits))
    return (f"Answer only from the context. Cite [n].\n"
            f"{context}\n\nQuestion: {question}")

question = "What is the annual fee for the Gold card?"
hits = retrieve(question)
for (doc, text), score in hits:
    print(f"retrieved {score:.2f}  {doc}: {text}")
print("\n" + build_prompt(question, hits))
# 7. Generate: send the prompt to the model (not shown)

# Q27: pick chunk size and overlap with an experiment,
# not a guess. Setup:  pip install scikit-learn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SECTIONS = [
    "Annual fees. The Gold card costs $95 per year. The "
    "Classic card has no annual fee.",
    "Foreign use. Gold card purchases abroad have no "
    "foreign transaction fee. Classic cards pay 3%.",
    "Lost cards. Call us at once. A replacement card "
    "arrives in 3 to 5 business days.",
    "Disputes. You have 60 days from the statement date "
    "to dispute a charge. Disputes are free.",
    "Rewards. Gold earns 2 points per dollar on travel. "
    "Points expire after 36 months without activity.",
] * 3          # repeat to make a longer document
DOC = " ".join(SECTIONS)

# (question, words the correct chunk must contain)
EVAL = [
    ("How much is the Gold card each year?", "$95"),
    ("Fee for using Classic card abroad?", "3%"),
    ("How long to dispute a charge?", "60 days"),
    ("When do reward points expire?", "36 months"),
    ("How fast does a replacement arrive?", "3 to 5"),
]

def chunk(text, size, overlap):
    step = size - overlap
    return [text[i:i + size]
            for i in range(0, len(text), step)]

def recall_at_k(chunks, k=1):
    vec = TfidfVectorizer().fit(chunks)
    m = vec.transform(chunks)
    hits = 0
    for q, answer in EVAL:
        s = cosine_similarity(vec.transform([q]), m)[0]
        top = [chunks[i] for i in s.argsort()[::-1][:k]]
        hits += any(answer in c for c in top)
    return hits / len(EVAL)

print("size overlap chunks recall@1")
for size in (40, 80, 160, 320, 640):
    for overlap in (0, size // 4):
        chunks = chunk(DOC, size, overlap)
        r = recall_at_k(chunks)
        print(f"{size:4} {overlap:7} {len(chunks):6} {r:8.0%}")

# Q40: a minimal RAG service with an endpoint, logging
# and an evaluation script.
# Setup:  pip install fastapi uvicorn scikit-learn httpx
# Run:    uvicorn q040_rag_service:app --reload
# Eval:   python q040_rag_service.py
import json, logging, time, uuid
from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

PROMPT_VERSION = "rag-answer@v1"
CHUNKS = {
    "fees-1": "The Gold card has a $95 annual fee.",
    "disp-1": "You have 60 days to dispute a charge.",
    "lost-1": "Report a lost card in the app or by phone.",
}
IDS = list(CHUNKS)
vec = TfidfVectorizer().fit(CHUNKS.values())
matrix = vec.transform(CHUNKS.values())

log = logging.getLogger("rag")
log.setLevel(logging.INFO)
log.addHandler(logging.StreamHandler())  # JSON lines
app = FastAPI()

class Ask(BaseModel):
    question: str

def retrieve(question, k=2):
    s = cosine_similarity(vec.transform([question]), matrix)[0]
    return [IDS[i] for i in s.argsort()[::-1][:k]]

def generate(question, ids):
    # Replace with a real model call using PROMPT_VERSION
    return CHUNKS[ids[0]] + f" [{ids[0]}]"

@app.post("/ask")
def ask(body: Ask):
    rid, start = str(uuid.uuid4())[:8], time.perf_counter()
    ids = retrieve(body.question)
    answer = generate(body.question, ids)
    log.info(json.dumps({
        "request_id": rid, "prompt": PROMPT_VERSION,
        "question": body.question, "retrieved": ids,
        "ms": round((time.perf_counter() - start) * 1000)}))
    return {"request_id": rid, "answer": answer,
            "sources": ids}

EVAL = [("What is the Gold card fee?", "fees-1"),
        ("How long do I have to dispute?", "disp-1"),
        ("I lost my card", "lost-1")]

if __name__ == "__main__":
    from fastapi.testclient import TestClient
    client = TestClient(app)
    hits = 0
    for q, expected in EVAL:
        r = client.post("/ask", json={"question": q}).json()
        hits += expected in r["sources"]
    print(f"recall@2 through the API: {hits}/{len(EVAL)}")

# Q10: the same code against a hosted API or a model
# you run yourself (any OpenAI-compatible server,
# such as vLLM or Ollama).
# Setup:  pip install openai
import os
import time
from openai import OpenAI

BACKENDS = {
    "hosted": dict(base_url=None,
                   api_key=os.getenv("OPENAI_API_KEY"),
                   model="gpt-4o-mini"),
    "local": dict(base_url="http://localhost:11434/v1",
                  api_key="not-needed",
                  model="llama3.1:8b"),
}

def ask(backend, question):
    cfg = BACKENDS[backend]
    client = OpenAI(base_url=cfg["base_url"],
                    api_key=cfg["api_key"])
    start = time.perf_counter()
    reply = client.chat.completions.create(
        model=cfg["model"],
        messages=[{"role": "user", "content": question}],
        max_tokens=100)
    seconds = time.perf_counter() - start
    return reply.choices[0].message.content, seconds

backend = os.getenv("BACKEND", "local")
text, seconds = ask(backend, "Define RAG in one sentence.")
print(f"[{backend}, {seconds:.1f} s] {text}")

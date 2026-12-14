# Q38: cost of sending the whole document every time vs.
# sending only the retrieved chunks.
# Example prices (USD per million input tokens); use your
# provider's current prices.
PRICE_IN = 2.50
CACHED_DISCOUNT = 0.10    # cached input billed at 10%

doc_tokens = 120_000      # the full policy manual
chunk_tokens = 500
k = 6                      # chunks per question
question_tokens = 50
queries_per_day = 10_000

def daily_cost(tokens, cached_share=0.0):
    full = tokens * (1 - cached_share)
    cached = tokens * cached_share * CACHED_DISCOUNT
    return (full + cached) * PRICE_IN / 1e6 * queries_per_day

long_ctx = daily_cost(doc_tokens + question_tokens)
long_ctx_cached = daily_cost(doc_tokens + question_tokens,
                             cached_share=0.99)
rag = daily_cost(k * chunk_tokens + question_tokens)

print(f"whole document:          ${long_ctx:>10,.2f} per day")
print(f"whole doc, prompt cache: ${long_ctx_cached:>10,.2f}")
print(f"RAG, top {k} chunks:       ${rag:>10,.2f}")

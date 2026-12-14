def recall_at_k(eval_set, retriever, k=5):
    """eval_set: list of (question, correct_doc_id) pairs."""
    hits = 0
    for question, correct_id in eval_set:
        results = retriever.search(question, top_k=k)
        if correct_id in [doc.id for doc in results]:
            hits += 1
    return hits / len(eval_set)

# Low recall@5: the problem is retrieval.
# High recall@5 but wrong answers: the problem is generation.
print(f"recall@5 = {recall_at_k(eval_set, retriever):.0%}")

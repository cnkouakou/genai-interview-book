# Q6: keep a conversation inside a fixed token budget.
# Runs with plain Python; swap count_tokens for a real
# tokenizer (see Question 2) in production.

def count_tokens(text):
    return max(1, len(text) // 4)   # rough rule for English

def fit_to_budget(system, history, question,
                  budget, reserve_for_answer):
    limit = budget - reserve_for_answer
    used = count_tokens(system) + count_tokens(question)
    kept = []
    # Walk backwards: the newest turns matter most
    for turn in reversed(history):
        cost = count_tokens(turn["content"])
        if used + cost > limit:
            break
        kept.insert(0, turn)
        used += cost
    dropped = len(history) - len(kept)
    return [system] + kept + [question], used, dropped

system = "You are a helpful banking assistant."
history = [{"role": "user", "content": f"Turn {i}: " + "x" * 400}
           for i in range(40)]
question = "What did I ask about earlier?"

msgs, used, dropped = fit_to_budget(
    system, history, question,
    budget=4_000, reserve_for_answer=1_000)
print(f"kept {len(msgs) - 2} turns, dropped {dropped}, "
      f"{used} tokens used of 3,000 for input")

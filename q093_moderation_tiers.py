# Q93: a tiered moderation pipeline. Cheap checks see
# everything; the LLM sees only unclear cases; people see
# the hardest. Runs with plain Python; numbers are
# illustrative.
import random

random.seed(2)
posts = 1_000_000                    # per day

def classifier_score():
    # Probability of harm from a small, fast classifier.
    # Most posts are clearly fine; a few clearly are not.
    if random.random() < 0.03:
        return random.betavariate(8, 1)
    return random.betavariate(0.6, 12)

ALLOW_BELOW, BLOCK_ABOVE = 0.10, 0.90
LLM_UNSURE_SHARE = 0.15              # LLM sends to humans
COST = {"classifier": 0.00001, "llm": 0.002,
        "human": 0.25}               # USD per item

sample = [classifier_score() for _ in range(100_000)]
auto_allow = sum(s < ALLOW_BELOW for s in sample) / len(sample)
auto_block = sum(s > BLOCK_ABOVE for s in sample) / len(sample)
to_llm = 1 - auto_allow - auto_block

n_llm = posts * to_llm
n_human = n_llm * LLM_UNSURE_SHARE
cost = (posts * COST["classifier"] + n_llm * COST["llm"]
        + n_human * COST["human"])
print(f"classifier allows {auto_allow:.1%}, "
      f"blocks {auto_block:.1%}")
print(f"to LLM: {n_llm:,.0f}/day, to humans: {n_human:,.0f}")
llm_all = posts * COST["llm"]
print(f"LLM spend: ${n_llm * COST['llm']:,.0f}/day vs "
      f"${llm_all:,.0f} if the LLM saw every post")
print(f"total incl. classifier and people: ${cost:,.0f}/day")

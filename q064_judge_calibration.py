# Q64: before trusting an LLM judge, compare it with
# human labels and test for position bias.
# Setup:  pip install scikit-learn
from sklearn.metrics import cohen_kappa_score

# Pass (1) or fail (0) on the same 20 answers
human = [1, 1, 0, 1, 0, 1, 1, 0, 1, 1,
         0, 1, 1, 1, 0, 1, 0, 1, 1, 1]
judge = [1, 1, 0, 1, 1, 1, 1, 0, 1, 1,
         1, 1, 1, 1, 0, 1, 1, 1, 1, 1]

agree = sum(h == j for h, j in zip(human, judge)) / len(human)
kappa = cohen_kappa_score(human, judge)
false_pass = sum(j == 1 and h == 0
                 for h, j in zip(human, judge))
print(f"agreement {agree:.0%}, kappa {kappa:.2f}")
print(f"judge passed {false_pass} answers humans failed")

# Position bias: ask "which answer is better?", then ask
# again with the two answers swapped. A fair judge picks
# the same ANSWER both times. Results are illustrative.
# (winner in original order, winner in swapped order)
pairs = [("ans1", "ans1"), ("ans2", "ans2"),
         ("ans1", "ans2"), ("ans1", "ans1")]
same = sum(a == b for a, b in pairs)
print(f"same winner after swapping: {same}/{len(pairs)}")

# Q61: check that fine-tuning did not break general
# skills, and mix some general data back into training.
# Runs with plain Python. Scores are illustrative.

before = {"target task": 0.72, "general Q&A": 0.81,
          "math": 0.64, "French": 0.77, "safety refusals": 0.98}
after = {"target task": 0.89, "general Q&A": 0.79,
         "math": 0.51, "French": 0.62, "safety refusals": 0.91}

MAX_DROP = 0.03     # agree this limit before training

print(f"{'suite':16} before  after  change")
for suite in before:
    change = after[suite] - before[suite]
    flag = ("  <-- forgetting" if suite != "target task"
            and change < -MAX_DROP else "")
    print(f"{suite:16} {before[suite]:.2f}   {after[suite]:.2f}"
          f"  {change:+.2f}{flag}")

def training_mix(task_rows, general_rows, general_share):
    # Replay: keep some general examples in the mix
    n_general = int(len(task_rows) * general_share
                    / (1 - general_share))
    return task_rows + general_rows[:n_general]

mix = training_mix(["task"] * 4000, ["general"] * 5000, 0.2)
print(f"\nnext run: {len(mix)} rows, "
      f"{mix.count('general')} general (20%)")

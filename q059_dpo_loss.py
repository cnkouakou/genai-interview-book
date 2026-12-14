# Q59: what SFT data and preference data look like, and
# the DPO loss on one pair. Setup:  pip install numpy
import numpy as np

sft_example = {"messages": [
    {"role": "user", "content": "Explain APR simply."},
    {"role": "assistant",
     "content": "APR is the yearly cost of borrowing, "
                "including interest and some fees."}]}

preference_pair = {
    "prompt": "Explain APR simply.",
    "chosen": "APR is the yearly cost of borrowing, "
              "including interest and some fees.",
    "rejected": "APR, or Annual Percentage Rate, is a "
                "regulatory construct under Regulation Z..."}

def dpo_loss(pol_chosen, pol_rejected,
             ref_chosen, ref_rejected, beta=0.1):
    # Inputs: total log-probabilities of each answer under
    # the model being trained (pol) and a frozen copy (ref)
    margin = ((pol_chosen - ref_chosen)
              - (pol_rejected - ref_rejected))
    return -np.log(1 / (1 + np.exp(-beta * margin)))

# Before training: policy equals reference
print(f"start:        {dpo_loss(-40, -55, -40, -55):.3f}")
# After training: chosen more likely, rejected less likely
print(f"after update: {dpo_loss(-35, -70, -40, -55):.3f}")

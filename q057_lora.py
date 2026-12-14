# Q57: LoRA in NumPy. Train two small matrices A and B
# instead of the big weight matrix W.
# Setup:  pip install numpy
import numpy as np

d, r, alpha = 4096, 8, 16
rng = np.random.default_rng(0)
W = rng.normal(0, 0.02, (d, d))      # frozen
A = rng.normal(0, 0.01, (r, d))      # trainable
B = np.zeros((d, r))                 # trainable, starts 0

def forward(x):
    # Original output plus a low-rank update
    return W @ x + (alpha / r) * (B @ (A @ x))

x = rng.normal(size=d)
same = np.allclose(forward(x), W @ x)
print("starts identical to the base model:", same)

full = W.size
lora = A.size + B.size
print(f"one layer: full {full:,} vs LoRA {lora:,} "
      f"trainable ({lora / full:.2%})")

# After training, merge the update into W: no extra cost
# at inference time.
W_merged = W + (alpha / r) * (B @ A)
print("merged shape:", W_merged.shape)

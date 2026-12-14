# Q5: scaled dot-product self-attention in NumPy.
# Setup:  pip install numpy
import numpy as np

rng = np.random.default_rng(0)
tokens = ["the", "bank", "approved", "the", "loan"]
n, d_model, d_k = len(tokens), 8, 4

x = rng.normal(size=(n, d_model))      # token embeddings
W_q = rng.normal(size=(d_model, d_k))  # learned weights
W_k = rng.normal(size=(d_model, d_k))
W_v = rng.normal(size=(d_model, d_k))

Q, K, V = x @ W_q, x @ W_k, x @ W_v

# How well each query matches each key
scores = Q @ K.T / np.sqrt(d_k)

# Causal mask: a token may not look at later tokens
mask = np.triu(np.ones((n, n)), k=1).astype(bool)
scores[mask] = -np.inf

weights = np.exp(scores - scores.max(axis=1, keepdims=True))
weights /= weights.sum(axis=1, keepdims=True)  # softmax
output = weights @ V                    # mix of value vectors

np.set_printoptions(precision=2, suppress=True)
print("attention weights (row = token looking):")
for tok, row in zip(tokens, weights):
    print(f"{tok:>9}", row)
print("output shape:", output.shape)

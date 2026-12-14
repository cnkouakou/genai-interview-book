# Q12: what quantization does to memory and accuracy.
# Setup:  pip install numpy
import numpy as np

rng = np.random.default_rng(0)
w = rng.normal(0, 0.02, size=(4096, 4096)).astype(np.float32)
x = rng.normal(size=4096).astype(np.float32)

def quantize(w, bits):
    levels = 2 ** (bits - 1) - 1         # 127 for 8-bit
    scale = np.abs(w).max(axis=1, keepdims=True) / levels
    q = np.round(w / scale).astype(np.int8)
    return q, scale

y_ref = w @ x
for bits in (8, 4):
    q, scale = quantize(w, bits)
    y = (q * scale) @ x                  # dequantize, multiply
    err = np.abs(y - y_ref).mean() / np.abs(y_ref).mean()
    print(f"int{bits}: mean relative error {err:.2%}")

# Memory for the weights of a 7-billion-parameter model
params = 7e9
for name, bytes_per in [("fp16", 2), ("int8", 1),
                        ("int4", 0.5)]:
    print(f"{name}: {params * bytes_per / 1e9:.1f} GB")

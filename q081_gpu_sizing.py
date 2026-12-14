# Q81: how many GPUs to serve an open-weight model?
# Memory = weights + KV cache for all active requests.
# Runs with plain Python. Numbers are planning estimates.
import math

def plan(params_b, bytes_per_weight, layers, kv_heads,
         head_dim, context, concurrent, gpu_gb=80,
         usable=0.9):
    weights = params_b * 1e9 * bytes_per_weight / 1e9
    kv_per_token = 2 * layers * kv_heads * head_dim * 2
    kv = kv_per_token * context * concurrent / 1e9
    total = weights + kv
    gpus = math.ceil(total / (gpu_gb * usable))
    return weights, kv, total, gpus

# A 70B model shaped like Llama 3 70B:
# 80 layers, 8 key-value heads, 128 dims per head
for name, bpw in [("fp16", 2), ("int8", 1), ("int4", 0.5)]:
    w, kv, total, gpus = plan(70, bpw, 80, 8, 128,
                              context=8000, concurrent=32)
    print(f"{name}: weights {w:5.0f} GB + KV {kv:4.0f} GB "
          f"= {total:5.0f} GB -> {gpus} x 80 GB GPUs")

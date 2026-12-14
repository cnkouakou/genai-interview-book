# Q13: how much GPU memory the KV cache needs.
# Runs with plain Python.

def kv_cache_gb(layers, kv_heads, head_dim,
                seq_len, batch, bytes_per=2):
    # 2 = one key and one value per layer
    per_token = 2 * layers * kv_heads * head_dim * bytes_per
    return per_token * seq_len * batch / 1e9, per_token

# Example: a Llama-3-8B-style model
# (32 layers, 8 key-value heads, 128 dims per head, fp16)
cfg = dict(layers=32, kv_heads=8, head_dim=128)

for seq_len, batch in [(4_000, 1), (32_000, 1),
                       (8_000, 16), (128_000, 4)]:
    gb, per_token = kv_cache_gb(**cfg, seq_len=seq_len,
                                batch=batch)
    print(f"{seq_len:>7,} tokens x {batch:>2} users: "
          f"{gb:6.1f} GB")
print(f"per token: {per_token / 1024:.0f} KiB")

# Without grouped-query attention (32 KV heads instead
# of 8) the cache would be 4 times larger.

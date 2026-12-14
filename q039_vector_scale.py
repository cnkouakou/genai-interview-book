# Q39: estimate index size, and check whether you even
# need a vector database yet.
# Setup:  pip install numpy
import time
import numpy as np

def index_gb(n_vectors, dims, bytes_per=4, overhead=1.5):
    # overhead: rough extra memory for an HNSW graph
    return n_vectors * dims * bytes_per * overhead / 1e9

for n in (100_000, 10_000_000, 500_000_000):
    print(f"{n:>12,} vectors x 1024 dims: "
          f"{index_gb(n, 1024):8.1f} GB")

# Exact (brute-force) search on 200,000 vectors
rng = np.random.default_rng(0)
vecs = rng.normal(size=(200_000, 384)).astype(np.float32)
vecs /= np.linalg.norm(vecs, axis=1, keepdims=True)
query = vecs[123]

start = time.perf_counter()
scores = vecs @ query
top = np.argpartition(-scores, 10)[:10]
ms = (time.perf_counter() - start) * 1000
print(f"exact search over 200,000 vectors: {ms:.0f} ms")
# If this is fast enough, a simple library or your
# existing database may be all you need for now.

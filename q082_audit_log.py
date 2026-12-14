# Q82: an append-only audit trail. Each record holds what
# was decided and why, and the hash of the record before
# it, so any later edit is detectable.
# Runs with plain Python.
import hashlib
import json

def add(chain, record):
    prev = chain[-1]["hash"] if chain else "genesis"
    body = json.dumps({**record, "prev": prev},
                      sort_keys=True)
    chain.append({**record, "prev": prev,
                  "hash": hashlib.sha256(body.encode())
                  .hexdigest()})

def verify(chain):
    prev = "genesis"
    for i, r in enumerate(chain):
        body = {k: v for k, v in r.items() if k != "hash"}
        h = hashlib.sha256(json.dumps(
            body, sort_keys=True).encode()).hexdigest()
        if r["prev"] != prev or r["hash"] != h:
            return f"tampered at record {i}"
        prev = r["hash"]
    return "chain intact"

chain = []
add(chain, {"case": "C-1001", "time": "2026-12-01T10:02Z",
            "model": "model-x-2026-10",
            "prompt": "kyc-review@v3",
            "sources": ["policy-7.2", "doc-5531"],
            "output": "Flag: address mismatch",
            "reviewer": "j.okafor", "decision": "confirmed"})
add(chain, {"case": "C-1002", "time": "2026-12-01T10:09Z",
            "model": "model-x-2026-10",
            "prompt": "kyc-review@v3",
            "sources": ["policy-7.2"],
            "output": "No issues found",
            "reviewer": "j.okafor", "decision": "confirmed"})
print(verify(chain))
chain[0]["decision"] = "overridden"        # quiet edit
print(verify(chain))

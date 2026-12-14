# Q31: keep the index fresh by syncing only what changed.
# Runs with plain Python.
import hashlib

def fingerprint(text):
    return hashlib.sha256(text.encode()).hexdigest()[:12]

# What the index holds now: doc id -> content hash
index_manifest = {
    "fees.md": fingerprint("Gold card fee is $95."),
    "hours.md": fingerprint("Open 9 to 5."),
    "old-promo.md": fingerprint("Summer promo 2025."),
}

# Today's documents from the source system
source = {
    "fees.md": "Gold card fee is $99.",      # changed
    "hours.md": "Open 9 to 5.",              # unchanged
    "rewards.md": "Earn 2 points per dollar.",  # new
}                                            # promo deleted

def plan_sync(source, manifest):
    upsert, delete = [], []
    for doc_id, text in source.items():
        if manifest.get(doc_id) != fingerprint(text):
            upsert.append(doc_id)       # re-chunk, re-embed
    for doc_id in manifest:
        if doc_id not in source:
            delete.append(doc_id)       # remove its chunks
    return upsert, delete

upsert, delete = plan_sync(source, index_manifest)
print("re-embed:", upsert)
print("delete:  ", delete)
print("skip:    ", sorted(set(source) - set(upsert)))

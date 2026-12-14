# Q70: fine-tune an embedding model on domain pairs
# (question, passage that answers it).
# Setup:  pip install "sentence-transformers>=3" datasets
from datasets import Dataset
from sentence_transformers import (SentenceTransformer,
                                   SentenceTransformerTrainer,
                                   losses)
from sentence_transformers.evaluation import (
    InformationRetrievalEvaluator)
from sentence_transformers.training_args import (
    BatchSamplers, SentenceTransformerTrainingArguments)

pairs = [  # in practice: thousands of real pairs
    ("What is the NSF fee?",
     "A $35 fee applies when a payment is returned unpaid."),
    ("How long is a reg E claim open?",
     "Error disputes for electronic transfers may be filed "
     "within 60 days of the statement."),
    ("Can I get a provisional credit?",
     "During an investigation we may credit the amount "
     "temporarily."),
]
train = Dataset.from_dict({"anchor": [q for q, _ in pairs],
                           "positive": [p for _, p in pairs]})

# Held-out evaluation in the same format
queries = {"q1": "fee for a bounced payment"}
corpus = {"d1": pairs[0][1], "d2": pairs[1][1],
          "d3": pairs[2][1]}
relevant = {"q1": {"d1"}}
evaluator = InformationRetrievalEvaluator(
    queries, corpus, relevant, name="domain")

model = SentenceTransformer("all-MiniLM-L6-v2")
print("before:", evaluator(model))

# Other answers in the batch act as negatives
loss = losses.MultipleNegativesRankingLoss(model)
args = SentenceTransformerTrainingArguments(
    output_dir="emb-finetuned", num_train_epochs=3,
    per_device_train_batch_size=32, learning_rate=2e-5,
    batch_sampler=BatchSamplers.NO_DUPLICATES)
SentenceTransformerTrainer(model=model, args=args,
                           train_dataset=train,
                           loss=loss).train()
print("after:", evaluator(model))

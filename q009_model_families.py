# Q9: the three transformer families, side by side.
# Setup:  pip install torch transformers
from transformers import pipeline

# Encoder-only: reads the whole text both ways.
# Good for classification, search and extraction.
enc = pipeline("fill-mask", model="bert-base-uncased")
best = enc("The bank [MASK] my loan application.")[0]
print("encoder:", best["sequence"])

# Decoder-only: predicts the next token, left to right.
# Good for open-ended generation and chat.
dec = pipeline("text-generation", model="gpt2")
text = dec("The bank reviewed my loan application and",
           max_new_tokens=15, do_sample=False)
print("decoder:", text[0]["generated_text"])

# Encoder-decoder: reads the input, then writes a new
# text. Good for translation and summarization.
s2s = pipeline("text2text-generation", model="t5-small")
out = s2s("translate English to French: "
          "The bank approved my loan.")
print("enc-dec:", out[0]["generated_text"])

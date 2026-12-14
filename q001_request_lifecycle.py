# Q1: what happens between a prompt and a response.
# Setup:  pip install torch transformers
import time
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

torch.manual_seed(0)
tok = AutoTokenizer.from_pretrained("gpt2")
model = AutoModelForCausalLM.from_pretrained("gpt2").eval()

# 1. Tokenize the prompt
prompt = "The three stages of a RAG pipeline are"
ids = tok(prompt, return_tensors="pt").input_ids
print(ids.shape[1], "tokens:", tok.convert_ids_to_tokens(ids[0]))

out, cache, step_input = [], None, ids
start = time.perf_counter()
with torch.no_grad():
    for step in range(30):
        # 2. Step 0 is the prefill: the whole prompt at once.
        #    Later steps see one new token; the KV cache
        #    holds the rest.
        res = model(step_input, past_key_values=cache,
                    use_cache=True)
        cache = res.past_key_values
        # 3. Decode: turn scores into probabilities
        #    (temperature 0.7) and sample one token.
        logits = res.logits[0, -1] / 0.7
        probs = torch.softmax(logits, dim=-1)
        token = torch.multinomial(probs, num_samples=1)
        if step == 0:
            ttft = (time.perf_counter() - start) * 1000
            print(f"time to first token: {ttft:.0f} ms")
        if token.item() == tok.eos_token_id:
            break  # stop token
        out.append(token.item())
        step_input = token.unsqueeze(0)

# 4. Detokenize and report speed
total = time.perf_counter() - start
print("response:", tok.decode(out))
print(f"{len(out)} tokens, {len(out) / total:.1f} tokens/s")
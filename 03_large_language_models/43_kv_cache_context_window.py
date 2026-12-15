# Lesson 43: KV cache & context window
# Section: 03 · Large language models
# Run it:  python 43_kv_cache_context_window.py
# Or open the notebook in Google Colab (see the README).

n_tokens = 1000
# Without cache: every step recomputes attention for ALL tokens so far
no_cache = sum(t for t in range(1, n_tokens + 1))
# With cache: each step processes only the 1 new token (attends to cached K,V)
with_cache = n_tokens

# Compare the amount of work
print("token-passes without cache:", no_cache)
print("token-passes with cache   :", with_cache)
print(f"speedup ~{no_cache / with_cache:.0f}x")

# KV cache memory (rough): 2 * layers * heads * head_dim * tokens * bytes
layers, heads, hd, bytes_ = 32, 32, 128, 2
mem = 2 * layers * heads * hd * n_tokens * bytes_
print(f"KV cache for {n_tokens} tokens ~ {mem / 1e6:.0f} MB")

# Lesson 34: Multi-head attention - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# Built-in multi-head attention
nn.MultiheadAttention(embed_dim=8, num_heads=2, batch_first=True)

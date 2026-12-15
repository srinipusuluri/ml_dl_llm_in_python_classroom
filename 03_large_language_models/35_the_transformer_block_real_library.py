# Lesson 35: The transformer block - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# A full transformer layer in one line
nn.TransformerEncoderLayer(d_model=8, nhead=2, batch_first=True)

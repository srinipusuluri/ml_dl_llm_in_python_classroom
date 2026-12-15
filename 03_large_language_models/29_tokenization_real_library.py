# Lesson 29: Tokenization - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# pip install transformers
# Real tokenizers (BPE) from Hugging Face
from transformers import AutoTokenizer
tok = AutoTokenizer.from_pretrained("gpt2")
print(tok.tokenize("Tokenization is fun"))

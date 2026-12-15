# Lesson 36: A tiny language model (bigram) - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# pip install transformers torch
# A real pre-trained language model
from transformers import pipeline
gen = pipeline("text-generation", model="gpt2")
print(gen("The cat", max_new_tokens=10))

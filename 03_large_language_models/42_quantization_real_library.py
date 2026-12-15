# Lesson 42: Quantization - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# pip install bitsandbytes transformers
# Load a model in 4-bit to save memory
from transformers import BitsAndBytesConfig
cfg = BitsAndBytesConfig(load_in_4bit=True)

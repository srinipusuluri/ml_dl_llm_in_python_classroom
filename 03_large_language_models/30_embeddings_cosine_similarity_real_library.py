# Lesson 30: Embeddings & cosine similarity - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# pip install sentence-transformers
# Turns text into embedding vectors
from sentence_transformers import SentenceTransformer
vec = SentenceTransformer("all-MiniLM-L6-v2").encode(["hello world"])

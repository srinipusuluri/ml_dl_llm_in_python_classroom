# Lesson 40: RAG: retrieval-augmented generation
# Section: 03 · Large language models
# Run it:  python 40_rag_retrieval_augmented_generation.py
# Or open the notebook in Google Colab (see the README).

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Our small knowledge base
docs = [
    "Our refund policy allows returns within 30 days of purchase.",
    "Shipping takes 3 to 5 business days within the country.",
    "Premium support is available 24/7 for enterprise customers.",
]
question = "How long do I have to return an item?"

# TF-IDF turns text into numeric vectors
vec = TfidfVectorizer().fit(docs + [question])
# Cosine similarity between the question and every document
sims = cosine_similarity(vec.transform([question]), vec.transform(docs))[0]
best = sims.argmax()
print("similarities:", sims.round(2))
print("retrieved:", docs[best])

# Stuff the retrieved text into the prompt so the LLM answers from facts, not memory
prompt = f"Answer using only this context:\n{docs[best]}\n\nQuestion: {question}"
print("\n--- prompt sent to the LLM ---\n" + prompt)

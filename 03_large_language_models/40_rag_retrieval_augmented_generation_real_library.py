# Lesson 40: RAG: retrieval-augmented generation - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# A real RAG stack: embed the documents, store them in a vector database, search by similarity
# embeddings + vector DB (FAISS / Chroma / pgvector)
hits = vector_store.similarity_search(question, k=3)

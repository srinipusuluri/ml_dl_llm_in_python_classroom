# Lesson 25: Mini-batches & epochs - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# DataLoader handles batching and shuffling
loader = DataLoader(dataset, batch_size=32, shuffle=True)
for xb, yb in loader: ...

# Lesson 18: Layers & the forward pass - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# The same two-layer network in PyTorch
model = nn.Sequential(nn.Linear(3,5), nn.ReLU(), nn.Linear(5,2))
out = model(X)

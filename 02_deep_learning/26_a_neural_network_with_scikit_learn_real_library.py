# Lesson 26: A neural network with scikit-learn - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# The same network in PyTorch
model = nn.Sequential(nn.Linear(64,64), nn.ReLU(), nn.Linear(64,10))

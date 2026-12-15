# Lesson 20: Gradient descent - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# PyTorch optimizers do the gradient-descent update for you
opt = torch.optim.SGD(model.parameters(), lr=0.1)

# Lesson 21: Backpropagation: train a network on XOR - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# One PyTorch training step: autograd replaces our hand-written backward pass
loss = criterion(model(X), y)
optimizer.zero_grad()
loss.backward()      # autograd does the chain rule
optimizer.step()

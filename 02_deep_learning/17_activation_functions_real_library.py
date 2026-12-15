# Lesson 17: Activation functions - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# PyTorch has these built in (x is a torch tensor)
import torch
torch.relu(x); torch.sigmoid(x); torch.tanh(x)
torch.nn.functional.gelu(x)

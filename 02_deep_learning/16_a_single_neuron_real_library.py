# Lesson 16: A single neuron - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# PyTorch version: one neuron = a Linear layer followed by a Sigmoid
import torch.nn as nn
neuron = nn.Sequential(nn.Linear(3, 1), nn.Sigmoid())

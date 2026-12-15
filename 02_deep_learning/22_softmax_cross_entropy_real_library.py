# Lesson 22: Softmax & cross-entropy - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# Softmax + cross-entropy in one numerically stable call (logits = raw scores)
import torch.nn.functional as F
F.cross_entropy(logits, target)   # softmax + CE in one

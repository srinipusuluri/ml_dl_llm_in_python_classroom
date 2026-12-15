# Lesson 23: Optimizers: SGD, momentum, Adam - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# Optimizers with momentum / adaptive learning rates
torch.optim.SGD(params, lr=0.1, momentum=0.9)
torch.optim.Adam(params, lr=1e-3)

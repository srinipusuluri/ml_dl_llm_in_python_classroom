# Lesson 24: Regularization: L2 & dropout - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# Dropout layer and weight decay (L2 regularization) in PyTorch
nn.Dropout(0.5)
optimizer = torch.optim.AdamW(params, weight_decay=0.01)

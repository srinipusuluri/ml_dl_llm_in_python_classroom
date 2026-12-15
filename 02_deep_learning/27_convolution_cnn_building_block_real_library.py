# Lesson 27: Convolution (CNN building block) - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# A convolution layer: 1 input channel -> 8 learned 3x3 filters
nn.Conv2d(in_channels=1, out_channels=8, kernel_size=3)

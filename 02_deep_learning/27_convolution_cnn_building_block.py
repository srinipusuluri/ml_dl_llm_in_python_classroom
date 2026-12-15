# Lesson 27: Convolution (CNN building block)
# Section: 02 · Deep learning
# Run it:  python 27_convolution_cnn_building_block.py
# Or open the notebook in Google Colab (see the README).

import numpy as np

# A tiny 6x6 'image' with a vertical edge in the middle
img = np.array([[0,0,0,9,9,9]] * 6, dtype=float)   # dark left, bright right
# 3x3 filter that responds to a dark-to-bright change from left to right
kernel = np.array([[-1, 0, 1],
                   [-1, 0, 1],
                   [-1, 0, 1]], dtype=float)         # vertical edge detector

# Slide the kernel over the image (no padding), so the output is smaller
h, w = img.shape; k = kernel.shape[0]
out = np.zeros((h - k + 1, w - k + 1))
for i in range(out.shape[0]):
    for j in range(out.shape[1]):
        # Multiply the image patch by the kernel and add everything up
        out[i, j] = np.sum(img[i:i+k, j:j+k] * kernel)
print(out)   # large values mark the edge

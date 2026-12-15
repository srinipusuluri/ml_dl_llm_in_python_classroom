# Lesson 31: Positional encoding
# Section: 03 · Large language models
# Run it:  python 31_positional_encoding.py
# Or open the notebook in Google Colab (see the README).

import numpy as np

# Each position gets a unique sine/cosine pattern so the model knows word order
def positional_encoding(seq_len, d_model):
    pos = np.arange(seq_len)[:, None]
    i = np.arange(d_model)[None, :]
    # Different dimensions use different wavelengths
    angle = pos / np.power(10000, (2 * (i // 2)) / d_model)
    pe = np.zeros((seq_len, d_model))
    # Even dimensions use sin, odd dimensions use cos
    pe[:, 0::2] = np.sin(angle[:, 0::2])
    pe[:, 1::2] = np.cos(angle[:, 1::2])
    return pe

# 4 positions, 8 dimensions
pe = positional_encoding(4, 8)
print(pe.round(2))

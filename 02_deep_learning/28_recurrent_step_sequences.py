# Lesson 28: Recurrent step (sequences)
# Section: 02 · Deep learning
# Run it:  python 28_recurrent_step_sequences.py
# Or open the notebook in Google Colab (see the README).

import numpy as np
rng = np.random.default_rng(0)
# Weights: input -> hidden (Wx) and hidden -> hidden (Wh)
Wx = rng.normal(size=(3, 4)) * 0.5
Wh = rng.normal(size=(4, 4)) * 0.5
b = np.zeros(4)

sequence = rng.normal(size=(5, 3))     # 5 time steps, 3 features each
h = np.zeros(4)                        # initial hidden state
# Process one time step at a time, feeding the previous hidden state back in
for t, x_t in enumerate(sequence, 1):
    # New memory = tanh(current input + previous memory)
    h = np.tanh(x_t @ Wx + h @ Wh + b)
    print(f"t={t}  hidden state:", h.round(2))

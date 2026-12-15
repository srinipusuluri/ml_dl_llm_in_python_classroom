# Lesson 38: Perplexity
# Section: 03 · Large language models
# Run it:  python 38_perplexity.py
# Or open the notebook in Google Colab (see the README).

import numpy as np

# Probability the model assigned to each *correct* next token
probs_good = np.array([0.6, 0.5, 0.7, 0.4])
probs_bad  = np.array([0.1, 0.05, 0.2, 0.1])

# Perplexity = exp(average negative log probability): how many choices the model is torn between
ppl = lambda p: np.exp(-np.mean(np.log(p)))
print("good model perplexity:", round(ppl(probs_good), 2))
print("bad  model perplexity:", round(ppl(probs_bad), 2))

# Lesson 36: A tiny language model (bigram)
# Section: 03 · Large language models
# Run it:  python 36_a_tiny_language_model_bigram.py
# Or open the notebook in Google Colab (see the README).

import random
from collections import defaultdict, Counter

# A tiny training text
corpus = """the cat sat on the mat . the dog sat on the rug .
the cat saw the dog . the dog saw the cat ."""
words = corpus.split()

# Count which word follows which (the 'model' is just this table)
counts = defaultdict(Counter)
for a, b in zip(words, words[1:]):
    counts[a][b] += 1

print("after 'the':", dict(counts["the"]))

# Generate text: repeatedly sample the next word from the counts
random.seed(3)
word, out = "the", ["the"]
for _ in range(10):
    nxt = counts[word]
    word = random.choices(list(nxt), weights=nxt.values())[0]
    out.append(word)
print(" ".join(out))

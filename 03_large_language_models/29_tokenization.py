# Lesson 29: Tokenization
# Section: 03 · Large language models
# Run it:  python 29_tokenization.py
# Or open the notebook in Google Colab (see the README).

from collections import Counter

# Tiny training text; each word is split into characters plus an end marker '_'
text = "low lower lowest low low newer newest"
words = [list(w) + ["_"] for w in text.split()]

# Count every adjacent pair of symbols and return the most frequent one
def most_common_pair(words):
    pairs = Counter()
    for w in words:
        for a, b in zip(w, w[1:]):
            pairs[(a, b)] += 1
    return pairs.most_common(1)[0][0]

# Replace every occurrence of that pair with one merged symbol
def merge(words, pair):
    out = []
    for w in words:
        new, i = [], 0
        while i < len(w):
            if i < len(w) - 1 and (w[i], w[i+1]) == pair:
                new.append(w[i] + w[i+1]); i += 2
            else:
                new.append(w[i]); i += 1
        out.append(new)
    return out

# BPE: repeatedly merge the most common pair to build subword tokens
for step in range(1, 6):
    pair = most_common_pair(words)
    words = merge(words, pair)
    print(f"merge {step}: {pair}")
print(words[:3])

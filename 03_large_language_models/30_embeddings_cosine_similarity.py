# Lesson 30: Embeddings & cosine similarity
# Section: 03 · Large language models
# Run it:  python 30_embeddings_cosine_similarity.py
# Or open the notebook in Google Colab (see the README).

import numpy as np

emb = {                      # toy vectors: [animal-ness, vehicle-ness, size]
    "cat":   np.array([0.9, 0.0, 0.2]),
    "dog":   np.array([0.8, 0.1, 0.4]),
    "car":   np.array([0.0, 0.9, 0.7]),
    "truck": np.array([0.1, 0.9, 0.9]),
}
# Cosine similarity: 1 = same direction, 0 = unrelated
cos = lambda a, b: a @ b / (np.linalg.norm(a) * np.linalg.norm(b))

# Similar things (cat/dog, car/truck) should score higher than cat/car
for a, b in [("cat","dog"), ("car","truck"), ("cat","car")]:
    print(f"{a:5} vs {b:5}: {cos(emb[a], emb[b]):.3f}")

# Lesson 45: Evaluating LLM outputs
# Section: 03 · Large language models
# Run it:  python 45_evaluating_llm_outputs.py
# Or open the notebook in Google Colab (see the README).

# Test cases: a question plus a word the correct answer must contain
tests = [
    {"q": "Capital of France?",  "expect": "paris"},
    {"q": "2 + 2?",              "expect": "4"},
    {"q": "Largest planet?",     "expect": "jupiter"},
]
# pretend these came back from a model
answers = ["The capital is Paris.", "2 + 2 = 4", "Saturn"]

# Score each answer with a simple rule: does it contain the expected text?
passed = 0
for t, a in zip(tests, answers):
    ok = t["expect"] in a.lower()
    passed += ok
    print("PASS" if ok else "FAIL", "|", t["q"], "->", a)
print(f"score: {passed}/{len(tests)}")

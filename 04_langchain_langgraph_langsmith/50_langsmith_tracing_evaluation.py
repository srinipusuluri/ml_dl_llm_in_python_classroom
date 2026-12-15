# Lesson 50: LangSmith: tracing & evaluation
# Section: 04 · LangChain · LangGraph · LangSmith
# Run it:  python 50_langsmith_tracing_evaluation.py
# Or open the notebook in Google Colab (see the README).

import time, functools

RUNS = []          # what LangSmith would store as a trace tree
_depth = [0]

# Decorator that records the name, depth, output and time of every call
def traceable(fn):
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        run = {"name": fn.__name__, "depth": _depth[0]}
        RUNS.append(run)
        _depth[0] += 1
        t0 = time.perf_counter()
        try:
            run["output"] = fn(*args, **kwargs)
            return run["output"]
        finally:
            _depth[0] -= 1
            run["ms"] = round((time.perf_counter() - t0) * 1000, 2)
    return wrapper

@traceable
def retrieve(q):
    return ["doc about " + q]

@traceable
def generate(q, docs):
    return f"Answer to {q!r} using {len(docs)} doc(s)"

@traceable
def pipeline(q):
    return generate(q, retrieve(q))

# Run the pipeline; nested calls become child runs in the trace tree
pipeline("kv cache")
for r in RUNS:
    print("  " * r["depth"] + f"{r['name']}  ({r['ms']} ms)  ->  {r['output']}")

# Evaluation = dataset + target function + evaluator
# Test cases: (question, expected answer)
dataset = [("2+2", "4"), ("capital of France", "paris"), ("3*3", "9")]
# The app under test (the 3rd answer is wrong on purpose)
def target(q):
    return {"2+2": "4", "capital of France": "Paris", "3*3": "6"}[q]
# Evaluator: scores one output against the reference
def correct(output, reference):
    return output.lower() == reference

# Experiment = run the target on every example and score it
scores = [correct(target(q), ref) for q, ref in dataset]
print("experiment score:", sum(scores), "/", len(scores))

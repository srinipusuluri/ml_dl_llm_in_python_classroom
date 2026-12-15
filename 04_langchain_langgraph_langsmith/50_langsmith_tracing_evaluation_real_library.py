# Lesson 50: LangSmith: tracing & evaluation - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# pip install langsmith
# export LANGSMITH_TRACING=true
# export LANGSMITH_API_KEY=...
from langsmith import Client, traceable, evaluate

@traceable
def target_fn(inputs: dict) -> dict:
    # call your real chain/agent here
    return {"answer": "4" if inputs["q"] == "2+2" else "unknown"}

client = Client()
ds = client.create_dataset("math-demo")
client.create_examples(dataset_id=ds.id, examples=[
    {"inputs": {"q": "2+2"}, "outputs": {"answer": "4"}},
    {"inputs": {"q": "3*3"}, "outputs": {"answer": "9"}},
])

def correct(outputs: dict, reference_outputs: dict) -> bool:
    return outputs["answer"] == reference_outputs["answer"]

evaluate(target_fn, data="math-demo", evaluators=[correct], experiment_prefix="v1")

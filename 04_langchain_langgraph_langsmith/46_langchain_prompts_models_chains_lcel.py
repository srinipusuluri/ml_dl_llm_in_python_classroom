# Lesson 46: LangChain: prompts, models & chains (LCEL)
# Section: 04 · LangChain · LangGraph · LangSmith
# Run it:  python 46_langchain_prompts_models_chains_lcel.py
# Or open the notebook in Google Colab (see the README).

# A tiny re-creation of LangChain's pipe operator (LCEL)
# Every step exposes invoke(); '
# ' glues two steps into one new Runnable
class Runnable:
    def __init__(self, fn, name):
        self.fn, self.name = fn, name
    def invoke(self, x):
        return self.fn(x)
    def batch(self, xs):
        return [self.invoke(x) for x in xs]
    def __or__(self, other):
        return Runnable(lambda x: other.invoke(self.invoke(x)),
                        self.name + " | " + other.name)

# Step 1: fill a template. Step 2: a fake model. Step 3: clean the text
prompt = Runnable(lambda d: f"Explain {d['topic']} to a {d['level']}.", "prompt")
fake_llm = Runnable(lambda text: f"<model> Sure! ({text})", "llm")
parser = Runnable(lambda s: s.replace("<model> ", ""), "parser")

# Compose the three steps with the pipe operator
chain = prompt | fake_llm | parser
print("chain :", chain.name)
print("invoke:", chain.invoke({"topic": "overfitting", "level": "10-year-old"}))
# batch() runs the same chain on many inputs
print("batch :", chain.batch([
    {"topic": "KV cache", "level": "student"},
    {"topic": "RAG", "level": "manager"},
]))

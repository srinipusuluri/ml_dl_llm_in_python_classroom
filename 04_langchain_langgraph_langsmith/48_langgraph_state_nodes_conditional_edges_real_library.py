# Lesson 48: LangGraph: state, nodes & conditional edges - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# pip install langgraph
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    draft: str
    score: int
    tries: int

def write(s: State):  return {"draft": s["draft"] + " more detail.", "tries": s["tries"] + 1}
def review(s: State): return {"score": min(10, len(s["draft"]) // 10)}
def route(s: State):  return "done" if s["score"] >= 5 or s["tries"] >= 4 else "again"

g = StateGraph(State)
g.add_node("write", write)
g.add_node("review", review)
g.add_edge(START, "write")
g.add_edge("write", "review")
g.add_conditional_edges("review", route, {"again": "write", "done": END})
app = g.compile()

print(app.invoke({"draft": "Draft:", "score": 0, "tries": 0}))

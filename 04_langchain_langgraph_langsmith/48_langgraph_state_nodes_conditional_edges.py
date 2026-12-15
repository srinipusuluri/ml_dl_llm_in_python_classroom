# Lesson 48: LangGraph: state, nodes & conditional edges
# Section: 04 · LangChain · LangGraph · LangSmith
# Run it:  python 48_langgraph_state_nodes_conditional_edges.py
# Or open the notebook in Google Colab (see the README).

START, END = "__start__", "__end__"

# A mini LangGraph: nodes (functions), edges (what runs next), shared state (a dict)
class StateGraph:
    def __init__(self):
        self.nodes, self.edges, self.routers = {}, {}, {}
    def add_node(self, name, fn): self.nodes[name] = fn
    def add_edge(self, a, b): self.edges[a] = b
    def add_conditional_edges(self, a, router, mapping):
        self.routers[a] = (router, mapping)
    def compile(self): return self
    def invoke(self, state):
        node = self.edges[START]
        while node != END:
            state = {**state, **self.nodes[node](state)}   # merge partial update
            print(f"{node:7} -> {state}")
            if node in self.routers:
                router, mapping = self.routers[node]
                node = mapping[router(state)]
            else:
                node = self.edges[node]
        return state

# Nodes read the state and return only what changed
def write(s):  return {"draft": s["draft"] + " more detail.", "tries": s["tries"] + 1}
def review(s): return {"score": min(10, len(s["draft"]) // 10)}
# Router: decide whether to loop back or finish
def route(s):  return "done" if s["score"] >= 5 or s["tries"] >= 4 else "again"

# Build the graph
g = StateGraph()
g.add_node("write", write)
g.add_node("review", review)
g.add_edge(START, "write")
g.add_edge("write", "review")
g.add_conditional_edges("review", route, {"again": "write", "done": END})
app = g.compile()

# Run it; each step prints the state so you can follow the loop
final = app.invoke({"draft": "Draft:", "score": 0, "tries": 0})
print("FINAL:", final["tries"], "tries, score", final["score"])

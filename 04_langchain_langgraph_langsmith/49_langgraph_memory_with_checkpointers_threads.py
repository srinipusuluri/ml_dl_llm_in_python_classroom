# Lesson 49: LangGraph: memory with checkpointers & threads
# Section: 04 · LangChain · LangGraph · LangSmith
# Run it:  python 49_langgraph_memory_with_checkpointers_threads.py
# Or open the notebook in Google Colab (see the README).

class Checkpointer:
    """Saves state per thread_id, like LangGraph's InMemorySaver."""
    def __init__(self):
        self.store = {}
    def load(self, thread_id):
        return self.store.get(thread_id, {"messages": []})
    def save(self, thread_id, state):
        self.store[thread_id] = state

# The 'model': answers using the whole saved message history
def chat_node(state):
    msgs = state["messages"]
    names = [m["content"].split("I'm ")[1] for m in msgs if "I'm " in m["content"]]
    last = msgs[-1]["content"]
    if "my name" in last.lower():
        reply = f"Your name is {names[-1]}." if names else "I don't know your name yet."
    else:
        reply = "Nice to meet you!"
    return {"messages": msgs + [{"role": "assistant", "content": reply}]}

# invoke() = load saved state -> add user message -> run node -> save
class App:
    def __init__(self, checkpointer):
        self.cp = checkpointer
    def invoke(self, user_text, thread_id):
        state = self.cp.load(thread_id)                       # restore memory
        state = {"messages": state["messages"] + [{"role": "user", "content": user_text}]}
        state = chat_node(state)
        self.cp.save(thread_id, state)                        # checkpoint
        return state["messages"][-1]["content"]

# Same thread_id = shared memory; a new thread_id = fresh start
app = App(Checkpointer())
print("thread-1:", app.invoke("Hi, I'm Srini", "thread-1"))
print("thread-1:", app.invoke("What is my name?", "thread-1"))
print("thread-2:", app.invoke("What is my name?", "thread-2"))
print("messages saved in thread-1:", len(app.cp.store["thread-1"]["messages"]))

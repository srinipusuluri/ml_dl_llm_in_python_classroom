# Lesson 49: LangGraph: memory with checkpointers & threads - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# pip install langgraph langchain-anthropic
from langchain_anthropic import ChatAnthropic
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import StateGraph, MessagesState, START, END

model = ChatAnthropic(model="claude-sonnet-5-5")

def chat(state: MessagesState):
    return {"messages": [model.invoke(state["messages"])]}

g = StateGraph(MessagesState)
g.add_node("chat", chat)
g.add_edge(START, "chat")
g.add_edge("chat", END)
app = g.compile(checkpointer=InMemorySaver())

cfg = {"configurable": {"thread_id": "srini-1"}}
app.invoke({"messages": [{"role": "user", "content": "Hi, I'm Srini"}]}, cfg)
out = app.invoke({"messages": [{"role": "user", "content": "What is my name?"}]}, cfg)
print(out["messages"][-1].content)      # remembers, because same thread_id

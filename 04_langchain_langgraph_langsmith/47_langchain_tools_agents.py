# Lesson 47: LangChain: tools & agents
# Section: 04 · LangChain · LangGraph · LangSmith
# Run it:  python 47_langchain_tools_agents.py
# Or open the notebook in Google Colab (see the README).

import inspect, json

def tool(fn):
    """Turn a function into a tool: name + description + argument types."""
    params = {n: p.annotation.__name__ for n, p in inspect.signature(fn).parameters.items()}
    fn.spec = {"name": fn.__name__, "description": (fn.__doc__ or "").strip(), "args": params}
    return fn

@tool
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b

@tool
def get_weather(city: str) -> str:
    """Get the weather for a city."""
    return f"It's sunny in {city}."

# Registry the agent uses to find a tool by name
TOOLS = {t.__name__: t for t in (add, get_weather)}
for t in TOOLS.values():
    print("tool spec:", json.dumps(t.spec))

# A scripted 'model': first asks for a tool, then answers using the result
def fake_model(messages):
    last = messages[-1]
    if last["role"] == "user":
        return {"tool_call": {"name": "get_weather", "args": {"city": "Dallas"}}}
    return {"text": "Final answer -> " + last["content"]}

messages = [{"role": "user", "content": "Weather in Dallas?"}]
# Agent loop: ask model -> run tool if requested -> feed the result back -> repeat
while True:
    reply = fake_model(messages)
    if "tool_call" in reply:
        call = reply["tool_call"]
        result = TOOLS[call["name"]](**call["args"])
        print("agent ran tool:", call["name"], call["args"])
        messages.append({"role": "tool", "content": result})
    else:
        print(reply["text"])
        break

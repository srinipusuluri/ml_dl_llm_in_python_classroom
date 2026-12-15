# Lesson 47: LangChain: tools & agents - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# pip install langchain langchain-anthropic   (LangChain 1.x)
from langchain.agents import create_agent
from langchain_core.tools import tool

@tool
def get_weather(city: str) -> str:
    """Get the weather for a city."""
    return f"It's sunny in {city}."

agent = create_agent(
    model="anthropic:claude-sonnet-5-5",
    tools=[get_weather],
    system_prompt="You are a helpful assistant. Use tools when needed.",
)
result = agent.invoke({"messages": [{"role": "user", "content": "Weather in Dallas?"}]})
print(result["messages"][-1].content)

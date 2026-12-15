# Lesson 58: Claude Agent SDK: Claude Code as a library
# Section: 05 · Claude Code
# Run it:  python 58_claude_agent_sdk_claude_code_as_a_library.py
# Or open the notebook in Google Colab (see the README).

import asyncio

# Message types the SDK streams back (simplified)
class AssistantMessage:
    def __init__(self, text):
        self.text = text

class ToolUseMessage:
    def __init__(self, name, tool_input):
        self.name, self.input = name, tool_input

class ResultMessage:
    def __init__(self, result, cost):
        self.result, self.total_cost_usd = result, cost

async def query(prompt, allowed_tools):
    """Stand-in for claude_agent_sdk.query(): an async stream of messages."""
    yield AssistantMessage("Let me look at the code.")
    await asyncio.sleep(0)
    if "Read" in allowed_tools:
        yield ToolUseMessage("Read", {"file_path": "app.py"})
    yield AssistantMessage("Found 1 bug on line 3.")
    yield ResultMessage("1 bug: off-by-one in loop", 0.0123)

# Consume the stream with 'async for' and react to each message type
async def main():
    async for msg in query("Review app.py", allowed_tools=["Read", "Grep"]):
        kind = type(msg).__name__
        if isinstance(msg, AssistantMessage):
            print(kind, "->", msg.text)
        elif isinstance(msg, ToolUseMessage):
            print(kind, "->", msg.name, msg.input)
        else:
            print(kind, "->", msg.result, f"(cost: {msg.total_cost_usd} USD)")

# Top-level await works here; in a .py file use asyncio.run(main())
asyncio.run(main())

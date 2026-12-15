# Lesson 59: Claude API: tool use (function calling) loop
# Section: 05 · Claude Code
# Run it:  python 59_claude_api_tool_use_function_calling_loop.py
# Or open the notebook in Google Colab (see the README).

import json

# Scripted replies, shaped like real API responses
SCRIPT = iter([
    {"stop_reason": "tool_use", "content": [
        {"type": "text", "text": "I'll check the weather."},
        {"type": "tool_use", "id": "toolu_01", "name": "get_weather",
         "input": {"city": "Dallas"}}]},
    {"stop_reason": "end_turn", "content": [
        {"type": "text", "text": "It is 72F and sunny in Dallas."}]},
])

def fake_create(**kwargs):            # stands in for client.messages.create(...)
    return next(SCRIPT)

def get_weather(city):
    return {"city": city, "temp_f": 72, "sky": "sunny"}

TOOLS = {"get_weather": get_weather}

# Conversation history we send on every call
messages = [{"role": "user", "content": "Weather in Dallas?"}]
# Loop until Claude stops asking for tools (stop_reason != 'tool_use')
while True:
    resp = fake_create(model="claude-sonnet-5-5", max_tokens=500, messages=messages)
    messages.append({"role": "assistant", "content": resp["content"]})
    if resp["stop_reason"] != "tool_use":
        print("FINAL:", resp["content"][0]["text"])
        break
    # Run every requested tool, then send the results back as tool_result blocks
    results = []
    for block in resp["content"]:
        if block["type"] == "tool_use":
            out = TOOLS[block["name"]](**block["input"])
            print("tool call:", block["name"], block["input"], "->", out)
            results.append({"type": "tool_result", "tool_use_id": block["id"],
                            "content": json.dumps(out)})
    messages.append({"role": "user", "content": results})

print("messages in history:", len(messages))

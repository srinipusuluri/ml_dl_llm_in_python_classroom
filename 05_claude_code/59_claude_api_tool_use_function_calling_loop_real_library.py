# Lesson 59: Claude API: tool use (function calling) loop - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# pip install anthropic   (needs ANTHROPIC_API_KEY)
import json
import anthropic

client = anthropic.Anthropic()
tools = [{
    "name": "get_weather",
    "description": "Get current weather for a city",
    "input_schema": {"type": "object",
                     "properties": {"city": {"type": "string"}},
                     "required": ["city"]},
}]

def get_weather(city):
    return {"city": city, "temp_f": 72, "sky": "sunny"}

messages = [{"role": "user", "content": "Weather in Dallas?"}]
while True:
    resp = client.messages.create(model="claude-sonnet-5-5", max_tokens=1024,
                                  tools=tools, messages=messages)
    messages.append({"role": "assistant", "content": resp.content})
    if resp.stop_reason != "tool_use":
        break
    results = [{"type": "tool_result", "tool_use_id": b.id,
                "content": json.dumps(get_weather(**b.input))}
               for b in resp.content if b.type == "tool_use"]
    messages.append({"role": "user", "content": results})

print(resp.content[0].text)

# Bonus: cache a long, reused system prompt to cut cost and latency
# system=[{"type": "text", "text": LONG_TEXT, "cache_control": {"type": "ephemeral"}}]

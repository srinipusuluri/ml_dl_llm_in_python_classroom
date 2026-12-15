# Lesson 39: Prompts & chat templates - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# pip install anthropic
# Needs the ANTHROPIC_API_KEY environment variable
import anthropic
client = anthropic.Anthropic()
reply = client.messages.create(
    model="claude-sonnet-5-5", max_tokens=100,
    system=system, messages=messages[1:])
print(reply.content[0].text)

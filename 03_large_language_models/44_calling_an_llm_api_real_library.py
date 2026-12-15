# Lesson 44: Calling an LLM API - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# Same request, sent for real
import anthropic            # pip install anthropic
client = anthropic.Anthropic()   # reads ANTHROPIC_API_KEY
resp = client.messages.create(**request)
print(resp.content[0].text)

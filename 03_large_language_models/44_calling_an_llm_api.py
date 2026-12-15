# Lesson 44: Calling an LLM API
# Section: 03 · Large language models
# Run it:  python 44_calling_an_llm_api.py
# Or open the notebook in Google Colab (see the README).

import json

# Everything the API needs: model, limits, system prompt and the conversation
request = {
    "model": "claude-sonnet-5-5",
    "max_tokens": 200,
    "temperature": 0.3,
    "system": "You are a concise ML tutor.",
    "messages": [{"role": "user", "content": "Explain overfitting in one sentence."}],
}
# Show the request as the JSON that would be sent
print(json.dumps(request, indent=2))

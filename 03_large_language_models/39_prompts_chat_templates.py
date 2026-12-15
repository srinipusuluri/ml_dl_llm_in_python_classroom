# Lesson 39: Prompts & chat templates
# Section: 03 · Large language models
# Run it:  python 39_prompts_chat_templates.py
# Or open the notebook in Google Colab (see the README).

# System prompt sets the role; the examples teach the format (few-shot prompting)
system = "You are a helpful sentiment classifier. Answer with one word."
examples = [("I love this phone!", "positive"),
            ("Battery died in an hour.", "negative")]
question = "The screen is gorgeous."

# Build the chat as a list of role/content messages
messages = [{"role": "system", "content": system}]
# Each example is a user turn followed by the ideal assistant answer
for text, label in examples:
    messages.append({"role": "user", "content": text})
    messages.append({"role": "assistant", "content": label})
messages.append({"role": "user", "content": question})

# This is exactly what gets sent to the model
for m in messages:
    print(f"[{m['role']}] {m['content']}")

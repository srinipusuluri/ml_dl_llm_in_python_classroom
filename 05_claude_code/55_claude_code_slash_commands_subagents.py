# Lesson 55: Claude Code slash commands & subagents
# Section: 05 · Claude Code
# Run it:  python 55_claude_code_slash_commands_subagents.py
# Or open the notebook in Google Colab (see the README).

COMMAND_MD = """---
description: Fix a GitHub issue
argument-hint: [issue-number]
---
Fix GitHub issue $ARGUMENTS. Read the issue, write a failing test, then fix it.
"""
AGENT_MD = """---
name: code-reviewer
description: Expert code reviewer. Use proactively after code changes.
tools: Read, Grep, Glob
model: sonnet
---
You are a senior reviewer. List bugs first, then style issues.
"""

# Read the frontmatter (settings) and the body (the actual prompt) of a markdown file
def parse(md):
    _, front, body = md.split("---", 2)
    meta = {}
    for line in front.strip().splitlines():
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()
    return meta, body.strip()

meta, body = parse(COMMAND_MD)
# What the user types
typed = "/fix-issue 123"
name, _, arg = typed[1:].partition(" ")
print("command   :", name, "|", meta["description"])
print("expanded  :", body.replace("$ARGUMENTS", arg))
print()
# Subagent definition: its own prompt, limited tools and its own model
agent, instructions = parse(AGENT_MD)
print("subagent  :", agent["name"], "| tools:", agent["tools"], "| model:", agent["model"])
print("own prompt:", instructions)
print("It works in its own context window and returns only a summary.")

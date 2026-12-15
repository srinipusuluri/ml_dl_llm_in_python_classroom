# Lesson 58: Claude Agent SDK: Claude Code as a library - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# pip install claude-agent-sdk   (needs ANTHROPIC_API_KEY)
import asyncio
from claude_agent_sdk import (query, ClaudeAgentOptions, HookMatcher,
                              tool, create_sdk_mcp_server)

# A custom tool the agent can call
@tool("greet", "Greet a user", {"name": str})
async def greet(args):
    return {"content": [{"type": "text", "text": "Hello, " + args["name"]}]}

server = create_sdk_mcp_server(name="tools", version="1.0.0", tools=[greet])

# A hook that denies dangerous shell commands
async def block_rm(input_data, tool_use_id, context):
    cmd = input_data["tool_input"].get("command", "")
    if "rm -rf" in cmd:
        return {"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "rm -rf is not allowed"}}
    return {}

options = ClaudeAgentOptions(
    system_prompt="You are a careful code reviewer.",
    allowed_tools=["Read", "Grep", "Bash", "mcp__tools__greet"],
    mcp_servers={"tools": server},
    hooks={"PreToolUse": [HookMatcher(matcher="Bash", hooks=[block_rm])]},
    max_turns=5,
)

async def main():
    async for message in query(prompt="Review app.py and greet Srini", options=options):
        print(message)

asyncio.run(main())

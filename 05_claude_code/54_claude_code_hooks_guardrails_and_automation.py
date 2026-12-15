# Lesson 54: Claude Code hooks: guardrails and automation
# Section: 05 · Claude Code
# Run it:  python 54_claude_code_hooks_guardrails_and_automation.py
# Or open the notebook in Google Colab (see the README).

import json, re

def block_rm(event):
    """A PreToolUse hook: gets the event, exit code 2 means block."""
    cmd = event.get("tool_input", {}).get("command", "")
    if re.search(r"rm +-rf", cmd):
        return 2, "Blocked: rm -rf is not allowed"
    return 0, ""

def run_formatter(event):
    return 0, "formatted " + event["tool_input"]["file_path"]

# Settings: which hook runs for which event and tool (matcher is a regex)
HOOKS = {
    "PreToolUse":  [("Bash", block_rm)],
    "PostToolUse": [("Edit|Write", run_formatter)],
}

# Claude Code's side: build the JSON event, run matching hooks, honour exit code 2
def fire(event_name, tool, tool_input):
    event = {"hook_event_name": event_name, "tool_name": tool, "tool_input": tool_input}
    payload = json.dumps(event)                    # what a real hook reads on stdin
    for matcher, hook in HOOKS.get(event_name, []):
        if re.fullmatch(matcher, tool):
            code, msg = hook(json.loads(payload))
            print(f"{event_name}:{tool} -> exit {code} {msg}")
            if code == 2:
                return "BLOCKED"
    return "ALLOWED"

# Try a safe command, a dangerous one, and a post-edit hook
print(fire("PreToolUse", "Bash", {"command": "ls -la"}))
print(fire("PreToolUse", "Bash", {"command": "rm -rf /tmp/data"}))
print(fire("PostToolUse", "Edit", {"file_path": "app.py"}))

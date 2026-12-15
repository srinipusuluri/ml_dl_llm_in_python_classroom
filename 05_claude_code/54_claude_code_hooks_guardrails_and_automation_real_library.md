# Lesson 54: Claude Code hooks: guardrails and automation - the real tool / config

```
# File: .claude/settings.json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Bash",
        "hooks": [{ "type": "command", "command": "python3 .claude/hooks/block_rm.py" }] }
    ],
    "PostToolUse": [
      { "matcher": "Edit|Write",
        "hooks": [{ "type": "command", "command": "ruff format ." }] }
    ]
  }
}

# File: .claude/hooks/block_rm.py
import json, sys
data = json.load(sys.stdin)
cmd = data.get("tool_input", {}).get("command", "")
if "rm -rf" in cmd:
    print("Blocked: rm -rf is not allowed", file=sys.stderr)
    sys.exit(2)          # 2 = block and tell Claude why
sys.exit(0)
```

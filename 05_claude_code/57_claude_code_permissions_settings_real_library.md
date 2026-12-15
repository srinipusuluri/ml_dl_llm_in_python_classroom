# Lesson 57: Claude Code permissions & settings - the real tool / config

```
# File: .claude/settings.json   (shared with the team, commit it)
# Personal overrides: .claude/settings.local.json  |  global: ~/.claude/settings.json
{
  "permissions": {
    "allow": ["Bash(npm run test:*)", "Bash(git diff:*)", "Read(./src/**)"],
    "ask":   ["Bash(git push:*)"],
    "deny":  ["Read(./.env)", "Bash(curl:*)"]
  }
}

# Start in a stricter mode:
#   claude --permission-mode plan     (read-only planning, no edits)
# Manage rules interactively with:  /permissions
```

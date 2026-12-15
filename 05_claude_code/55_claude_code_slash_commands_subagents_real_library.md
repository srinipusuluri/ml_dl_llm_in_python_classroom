# Lesson 55: Claude Code slash commands & subagents - the real tool / config

```
# File: .claude/commands/fix-issue.md        (use it with:  /fix-issue 123)
---
description: Fix a GitHub issue
argument-hint: [issue-number]
---
Fix GitHub issue $ARGUMENTS. Read the issue, write a failing test, then fix it.

# File: .claude/agents/code-reviewer.md       (manage with:  /agents)
---
name: code-reviewer
description: Expert code reviewer. Use proactively after code changes.
tools: Read, Grep, Glob
model: sonnet
---
You are a senior reviewer. List bugs first, then style issues.

# In a session:  > use the code-reviewer subagent on my last change
```

# Lesson 53: Claude Code skills: SKILL.md - the real tool / config

```
# File: .claude/skills/pr-review/SKILL.md
# (personal skills go in ~/.claude/skills/pr-review/SKILL.md)
---
name: pr-review
description: Review a pull request for bugs, missing tests and style. Use when the user asks to review code or a PR.
allowed-tools: Read, Grep, Bash(git diff:*)
---
# PR review steps
1. Run git diff against the base branch and read it.
2. List bugs, then missing tests, then style nits.
3. End with a one-line verdict.

# Extra files next to SKILL.md (scripts/, reference.md) are read only when needed.
```

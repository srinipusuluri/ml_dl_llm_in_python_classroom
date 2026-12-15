# Lesson 53: Claude Code skills: SKILL.md
# Section: 05 · Claude Code
# Run it:  python 53_claude_code_skills_skill_md.py
# Or open the notebook in Google Colab (see the README).

PR_MD = """---
name: pr-review
description: Review a pull request (PR) for bugs, missing tests and style. Use when asked to review code.
---
# PR review steps
1. Read the diff.
2. List bugs, then missing tests, then style nits.
3. End with a one-line verdict.
"""
SQL_MD = """---
name: sql-helper
description: Write and explain SQL queries for databases and tables.
---
# SQL steps
1. Ask which tables exist.
2. Write the query, then explain each clause.
"""

# Split the '---' frontmatter (name, description) from the instructions body
def parse(md):
    _, front, body = md.split("---", 2)
    meta = {}
    for line in front.strip().splitlines():
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()
    return meta, body.strip()

# Level 1: only name + description stay in context
skills = [parse(PR_MD), parse(SQL_MD)]

print("ALWAYS IN CONTEXT (name + description only):")
for meta, body in skills:
    print(f"- {meta['name']}: {meta['description']}")

# Ignore filler words when matching a request to a description
STOP = {"the", "a", "is", "of", "for", "and", "to", "you", "can", "this", "use", "when", "asked", "what"}
def words(t):
    return {w.strip(".,?()").lower() for w in t.split()} - STOP

def pick(request):
    best = max(skills, key=lambda s: len(words(request) & words(s[0]["description"])))
    overlap = len(words(request) & words(best[0]["description"]))
    return best if overlap >= 2 else None

print()
# Level 2: load the full body only when a request matches
for req in ["Can you review this PR for bugs?", "What is the capital of France?"]:
    s = pick(req)
    if s:
        print(f"{req!r} -> loads skill '{s[0]['name']}' (+{len(s[1]) // 4} tokens)")
    else:
        print(f"{req!r} -> no skill loaded")

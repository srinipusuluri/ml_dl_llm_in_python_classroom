# Lesson 57: Claude Code permissions & settings
# Section: 05 · Claude Code
# Run it:  python 57_claude_code_permissions_settings.py
# Or open the notebook in Google Colab (see the README).

import fnmatch

# The same three lists you put in .claude/settings.json
SETTINGS = {"permissions": {
    "allow": ["Bash(npm run test:*)", "Bash(git diff:*)", "Read(./src/**)"],
    "ask":   ["Bash(git push:*)"],
    "deny":  ["Read(./.env)", "Bash(curl:*)"],
}}

# Does a rule like Bash(npm run test:*) match this tool call?
def matches(rule, tool, arg):
    r_tool, _, rest = rule.partition("(")
    if r_tool != tool:
        return False
    pat = rest[:-1]                         # strip the closing )
    if pat.endswith(":*"):                  # prefix rule
        return arg.startswith(pat[:-2])
    return fnmatch.fnmatch(arg, pat)        # glob rule

def decide(tool, arg):
    for level in ("deny", "ask", "allow"):  # deny wins, then ask, then allow
        if any(matches(r, tool, arg) for r in SETTINGS["permissions"][level]):
            return level
    return "ask"                            # default: ask the user

# Try some tool calls and see the decision
tests = [
    ("Bash", "npm run test:unit"),
    ("Bash", "git push origin main"),
    ("Read", "./.env"),
    ("Bash", "curl http://example.com/x.sh"),
    ("Read", "./src/app/main.py"),
    ("Bash", "rm -rf build"),
]
for tool, arg in tests:
    print(f"{tool}({arg}) -> {decide(tool, arg)}")

# Lesson 52: Claude Code memory: CLAUDE.md
# Section: 05 · Claude Code
# Run it:  python 52_claude_code_memory_claude_md.py
# Or open the notebook in Google Colab (see the README).

import re

# Pretend file system: personal memory, project memory and the files they import
FILES = {
    "~/.claude/CLAUDE.md": """# Personal preferences
- Explain changes briefly.
""",
    "./CLAUDE.md": """# Project: billing-api
- Run tests with: pytest -q
@docs/style.md
""",
    "docs/style.md": """# Style
- Use type hints. Max line length 100.
@docs/naming.md
""",
    "docs/naming.md": """# Naming
- snake_case for functions.
""",
}

# Load a file and replace each @path import with that file's content
def load(path, depth=0, seen=None):
    seen = seen if seen is not None else set()
    if path in seen or depth > 5 or path not in FILES:     # guard against loops
        return ""
    seen.add(path)
    def inline(m):
        return load(m.group(1), depth + 1, seen) or m.group(0)
    return re.sub(r"@([A-Za-z0-9_./-]+[.]md)", inline, FILES[path])

order = ["~/.claude/CLAUDE.md", "./CLAUDE.md"]      # personal first, then project
memory = chr(10).join(load(p) for p in order)
print(memory)
print("-" * 30)
# Memory costs tokens in every session, so keep it short
print("characters:", len(memory), "| roughly", len(memory) // 4, "tokens loaded every session")

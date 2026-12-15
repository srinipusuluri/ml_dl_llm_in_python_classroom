# Lesson 51: Claude Code: the agent loop (read, edit, run)
# Section: 05 · Claude Code
# Run it:  python 51_claude_code_the_agent_loop_read_edit_run.py
# Or open the notebook in Google Colab (see the README).

# A fake project: path -> file contents
files = {"calc.py": """def add(a, b):
    return a - b
"""}

# Our 'test suite': load calc.py and check add(2, 3)
def run_tests():
    ns = {}
    exec(files["calc.py"], ns)
    return "PASS" if ns["add"](2, 3) == 5 else "FAIL: add(2, 3) != 5"

def read(path):
    return files[path]

def edit(path, old, new):
    files[path] = files[path].replace(old, new)
    return "edited " + path

# The tools Claude Code can use: Read, Edit and Bash
TOOLS = {"Read": read, "Edit": edit, "Bash": lambda cmd: run_tests()}

def fake_claude(history):
    """Stand-in for the model: picks the next action from what it has seen."""
    last = str(history[-1])
    if len(history) == 1:        return ("Bash", ("pytest",))
    if last.startswith("FAIL"):  return ("Read", ("calc.py",))
    if "a - b" in last:          return ("Edit", ("calc.py", "a - b", "a + b"))
    if last.startswith("edited"):return ("Bash", ("pytest",))
    return ("DONE", ())

# The loop: decide -> act -> observe -> repeat until DONE
history = ["Fix the failing test in calc.py"]
for step in range(1, 8):
    action, args = fake_claude(history)
    if action == "DONE":
        print("Claude: tests pass, task complete.")
        break
    obs = TOOLS[action](*args)
    print(f"step {step}: {action}{args} -> {str(obs).strip()[:40]!r}")
    history.append(obs)

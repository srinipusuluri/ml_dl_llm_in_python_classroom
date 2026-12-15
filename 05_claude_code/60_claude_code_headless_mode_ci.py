# Lesson 60: Claude Code headless mode & CI
# Section: 05 · Claude Code
# Run it:  python 60_claude_code_headless_mode_ci.py
# Or open the notebook in Google Colab (see the README).

import json, shlex

# Build a safely quoted command line for headless (print) mode
def build_cmd(prompt, tools, max_turns=3):
    parts = ["claude", "-p", prompt, "--output-format", "json",
             "--allowedTools", ",".join(tools), "--max-turns", str(max_turns)]
    return " ".join(shlex.quote(p) for p in parts)

print(build_cmd("Summarize the failing tests", ["Read", "Grep", "Bash(pytest:*)"]))

# What the command prints (simplified sample)
sample = '{"type":"result","subtype":"success","is_error":false,"result":"2 tests fail: test_add, test_sub","total_cost_usd":0.0214,"num_turns":3,"session_id":"abc123"}'
res = json.loads(sample)

# CI rule: fail the job on error, or when the cost goes over budget
def ci_gate(res, budget=0.05):
    if res["is_error"]:
        return 1, "agent errored"
    if res["total_cost_usd"] > budget:
        return 1, "over budget"
    return 0, "ok"

code, why = ci_gate(res)
print("result :", res["result"])
print("cost   : $", res["total_cost_usd"], "| turns:", res["num_turns"])
print("CI exit:", code, why)

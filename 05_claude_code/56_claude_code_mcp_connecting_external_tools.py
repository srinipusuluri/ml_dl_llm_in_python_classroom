# Lesson 56: Claude Code + MCP: connecting external tools
# Section: 05 · Claude Code
# Run it:  python 56_claude_code_mcp_connecting_external_tools.py
# Or open the notebook in Google Colab (see the README).

import json

def add(a, b):
    return a + b

# Server side: the tools this MCP server offers
SERVER_TOOLS = {
    "add": {
        "fn": add,
        "description": "Add two numbers",
        "inputSchema": {"type": "object",
                        "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
                        "required": ["a", "b"]},
    },
}

def handle(req):
    """The server side: answer one JSON-RPC request."""
    m = req["method"]
    if m == "tools/list":
        result = {"tools": [{"name": n, "description": t["description"],
                             "inputSchema": t["inputSchema"]} for n, t in SERVER_TOOLS.items()]}
    elif m == "tools/call":
        p = req["params"]
        out = SERVER_TOOLS[p["name"]]["fn"](**p["arguments"])
        result = {"content": [{"type": "text", "text": str(out)}]}
    else:
        return {"jsonrpc": "2.0", "id": req["id"],
                "error": {"code": -32601, "message": "Method not found"}}
    return {"jsonrpc": "2.0", "id": req["id"], "result": result}

# The client side (Claude Code): discover tools, then call one
r1 = handle({"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
print("discovered:", [t["name"] for t in r1["result"]["tools"]])
# tools/call runs the tool and returns content blocks
r2 = handle({"jsonrpc": "2.0", "id": 2, "method": "tools/call",
             "params": {"name": "add", "arguments": {"a": 2, "b": 40}}})
print(json.dumps(r2))

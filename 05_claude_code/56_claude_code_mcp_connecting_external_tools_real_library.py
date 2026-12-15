# Lesson 56: Claude Code + MCP: connecting external tools - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# 1) A real MCP server (pip install mcp)  -> server.py
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("calc")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

if __name__ == "__main__":
    mcp.run()

# 2) Register it with Claude Code
#    claude mcp add calc -- python server.py
#    (or commit a project file named .mcp.json:)
# { "mcpServers": { "calc": { "command": "python", "args": ["server.py"] } } }

# 3) In a session, run /mcp to see connected servers, then:
#    > use the calc tool to add 2 and 40

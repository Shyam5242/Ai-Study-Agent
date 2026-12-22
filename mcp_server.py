"""MCP server exposing the progress tools."""
from mcp.server.fastmcp import FastMCP

import tracker

mcp = FastMCP("study-tracker")
for tool in (tracker.save_score, tracker.get_weak_topics, tracker.plan_revision):
    mcp.tool()(tool)

if __name__ == "__main__":
    mcp.run()

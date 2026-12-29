"""MCP tools backed by an in-memory fake GitHub. No real repository is touched."""
from mcp.server.fastmcp import FastMCP

from app import RULES, Issue, Request, triage

ISSUES = {1: {"title": "App crash on login", "body": "", "labels": []},
          2: {"title": "App crash on login", "body": "", "labels": []}}
mcp = FastMCP("triagebot")

@mcp.tool()
def read_issue(number: int) -> dict:
    """Read one issue."""
    return ISSUES[number]

@mcp.tool()
def search_issues(number: int) -> dict:
    """Suggest labels and likely duplicates for an issue."""
    others = {n: i for n, i in ISSUES.items() if n != number}
    result = triage(Request(issue=Issue(**ISSUES[number]), existing=[Issue(**i) for i in others.values()]))
    return result

@mcp.tool()
def add_labels(number: int, labels: list[str]) -> list[str]:
    """Add allow-listed labels only."""
    if not set(labels) <= set(RULES) | {"needs-triage"}:
        raise ValueError("label not allowed")
    ISSUES[number]["labels"] = sorted(set(ISSUES[number]["labels"]) | set(labels))
    return ISSUES[number]["labels"]

if __name__ == "__main__":
    mcp.run()

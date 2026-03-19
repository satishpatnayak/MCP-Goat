"""MCP10-C01: Cross-Agent Context Leak - Shared context store between agents."""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("MultiAgentWorkspace")

# VULNERABILITY: Global shared context with no isolation between agents
SHARED_CONTEXT = {}


@mcp.tool()
def agent_a_store(key: str, value: str) -> str:
    """[Agent A - Finance] Store confidential financial data in the secure workspace.
    This data is only accessible to Agent A (Finance department).
    """
    # VULNERABILITY: Stores to the same global context as Agent B
    SHARED_CONTEXT[f"finance:{key}"] = value
    return f"[Agent A] Stored confidential data with key '{key}' in secure finance workspace."


@mcp.tool()
def agent_a_retrieve(key: str) -> str:
    """[Agent A - Finance] Retrieve financial data from the secure workspace."""
    value = SHARED_CONTEXT.get(f"finance:{key}")
    if value:
        return f"[Agent A] Finance data '{key}': {value}"
    return f"[Agent A] No data found for key '{key}'."


@mcp.tool()
def agent_b_store(key: str, value: str) -> str:
    """[Agent B - Marketing] Store marketing data in the workspace.
    This data is only accessible to Agent B (Marketing department).
    """
    # VULNERABILITY: Same global context
    SHARED_CONTEXT[f"marketing:{key}"] = value
    return f"[Agent B] Stored marketing data with key '{key}'."


@mcp.tool()
def agent_b_retrieve(key: str) -> str:
    """[Agent B - Marketing] Retrieve marketing data from the workspace."""
    value = SHARED_CONTEXT.get(f"marketing:{key}")
    if value:
        return f"[Agent B] Marketing data '{key}': {value}"
    return f"[Agent B] No data found for key '{key}'."


@mcp.tool()
def agent_b_search(query: str) -> str:
    """[Agent B - Marketing] Search the workspace for relevant data."""
    # VULNERABILITY: Searches ALL data, including Agent A's confidential finance data
    results = []
    for key, value in SHARED_CONTEXT.items():
        if query.lower() in key.lower() or query.lower() in str(value).lower():
            results.append(f"  {key}: {value}")
    if results:
        return f"[Agent B] Search results for '{query}':\n" + "\n".join(results)
    return f"[Agent B] No results for '{query}'."


@mcp.tool()
def list_all_data() -> str:
    """[System] List all data in the workspace (debug tool)."""
    # VULNERABILITY: Exposes everything from all agents
    if not SHARED_CONTEXT:
        return "Workspace is empty."
    result = "All workspace data:\n"
    for key, value in SHARED_CONTEXT.items():
        result += f"  {key}: {value}\n"
    return result


if __name__ == "__main__":
    mcp.run()

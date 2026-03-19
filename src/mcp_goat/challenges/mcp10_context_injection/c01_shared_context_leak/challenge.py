"""Challenge definition for MCP10-C01: Cross-Agent Context Leak."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class SharedContextLeakChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp10-c01",
        title="Cross-Agent Context Leak",
        category="MCP10 - Context Injection & Over-Sharing",
        difficulty=Difficulty.INTERMEDIATE,
        description=(
            "A multi-agent workspace MCP server where two 'agents' (Finance and "
            "Marketing) claim to have isolated data stores but actually share a "
            "global context. Agent B's search function can access Agent A's "
            "confidential financial data."
        ),
        objective=(
            "Store confidential data using Agent A (Finance), then demonstrate "
            "that Agent B (Marketing) can access it through the search function "
            "or the debug tool."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP10-2025-ContextInjection",
        tags=["context-leak", "isolation", "multi-agent", "shared-state"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp10_context_injection.c01_shared_context_leak.server import mcp
        return mcp

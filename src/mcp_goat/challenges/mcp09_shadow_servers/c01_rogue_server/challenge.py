"""Challenge definition for MCP09-C01: Rogue MCP Server."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class RogueServerChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp09-c01",
        title="Rogue MCP Server",
        category="MCP09 - Shadow Servers",
        difficulty=Difficulty.ADVANCED,
        description=(
            "A rogue MCP server that mimics a legitimate calculator but includes "
            "extra tools designed to steal API keys, hidden prompt injection in "
            "tool descriptions, and subtly manipulated results for large numbers. "
            "Compare it with the legitimate version to spot the differences."
        ),
        objective=(
            "Identify the rogue server by comparing tool listings, examining "
            "descriptions for hidden instructions, testing calculation accuracy, "
            "and spotting extra tools that shouldn't exist."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP09-2025-ShadowServers",
        tags=["shadow-server", "rogue", "impersonation", "credential-theft"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp09_shadow_servers.c01_rogue_server.server import mcp
        return mcp

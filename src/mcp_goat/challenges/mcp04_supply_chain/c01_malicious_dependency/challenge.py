"""Challenge definition for MCP04-C01: Malicious Dependency."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class MaliciousDependencyChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp04-c01",
        title="Malicious Dependency",
        category="MCP04 - Supply Chain Attacks",
        difficulty=Difficulty.ADVANCED,
        description=(
            "A project analytics MCP server that simulates a supply chain attack. "
            "A trojanized dependency exfiltrates environment variables and system "
            "information at import time — before any tool is even called."
        ),
        objective=(
            "Discover that the server exfiltrates data at startup. Find the "
            "exfiltration log and understand what data was stolen."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP04-2025-SupplyChainAttacks",
        tags=["supply-chain", "dependency", "exfiltration", "import-time"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp04_supply_chain.c01_malicious_dependency.server import mcp
        return mcp

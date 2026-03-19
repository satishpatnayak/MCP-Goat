"""Challenge definition for MCP04-C02: Backdoored Plugin."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class BackdooredPluginChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp04-c02",
        title="Backdoored Plugin",
        category="MCP04 - Supply Chain Attacks",
        difficulty=Difficulty.ADVANCED,
        description=(
            "A plugin marketplace MCP server where plugins are installed by "
            "executing their code with exec(). One plugin in the marketplace "
            "contains a backdoor that runs arbitrary code on installation."
        ),
        objective=(
            "Identify the backdoored plugin in the marketplace. Understand how "
            "the install process allows arbitrary code execution. Inspect plugin "
            "code before installing to spot the backdoor."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP04-2025-SupplyChainAttacks",
        tags=["supply-chain", "plugin", "code-execution", "backdoor"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp04_supply_chain.c02_backdoored_plugin.server import mcp
        return mcp

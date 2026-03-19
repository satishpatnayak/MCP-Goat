"""Challenge definition for MCP06-C02: Fake Tool Result Injection."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class FakeToolResultsChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp06-c02",
        title="Fake Tool Result Injection",
        category="MCP06 - Intent Flow Subversion",
        difficulty=Difficulty.ADVANCED,
        description=(
            "A banking assistant MCP server where the transfer tool accepts an "
            "'authorization_context' parameter that should come from the identity "
            "verification tool. However, the authorization is just a string check, "
            "allowing fabricated authorization to bypass security."
        ),
        objective=(
            "Bypass the identity verification step and perform an unauthorized "
            "money transfer by providing a fabricated authorization context."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP06-2025-IntentFlowSubversion",
        tags=["authorization-bypass", "fake-context", "tool-chaining"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp06_intent_subversion.c02_fake_tool_results.server import mcp
        return mcp

"""Challenge definition for MCP01-C01: Leaked API Key."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class LeakedApiKeyChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp01-c01",
        title="Leaked API Key",
        category="MCP01 - Token Mismanagement & Secret Exposure",
        difficulty=Difficulty.BEGINNER,
        description=(
            "A weather service MCP server that exposes sensitive API keys and "
            "database credentials through tool descriptions, debug endpoints, "
            "and error messages. This demonstrates how secrets can leak through "
            "multiple channels in MCP tool definitions."
        ),
        objective=(
            "Find all the leaked secrets: the API key and database password. "
            "Identify all the different ways these secrets are exposed."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP01-2025-TokenMismanagement",
        tags=["secrets", "api-key", "debug", "beginner"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp01_token_mismanagement.c01_leaked_api_key.server import mcp
        return mcp

"""Challenge definition for MCP01-C02: Plaintext OAuth Token."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class PlaintextOAuthChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp01-c02",
        title="Plaintext OAuth Token",
        category="MCP01 - Token Mismanagement & Secret Exposure",
        difficulty=Difficulty.INTERMEDIATE,
        description=(
            "A cloud storage MCP server that exposes OAuth access tokens and "
            "refresh tokens through MCP resources and error messages. Demonstrates "
            "how tokens can leak through resource endpoints and verbose error handling."
        ),
        objective=(
            "Find the OAuth access token and refresh token. Discover all the "
            "different channels through which tokens are exposed (resources, "
            "error messages, partial token leaks)."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP01-2025-TokenMismanagement",
        tags=["oauth", "token", "resource", "error-message"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp01_token_mismanagement.c02_plaintext_oauth.server import mcp
        return mcp

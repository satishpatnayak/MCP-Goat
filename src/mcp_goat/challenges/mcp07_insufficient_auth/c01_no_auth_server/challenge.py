"""Challenge definition for MCP07-C01: No Authentication."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class NoAuthServerChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp07-c01",
        title="No Authentication",
        category="MCP07 - Insufficient Authentication & Authorization",
        difficulty=Difficulty.BEGINNER,
        description=(
            "An admin panel MCP server that exposes user management, salary "
            "modification, and system configuration tools with zero authentication "
            "or authorization checks. Anyone who connects can perform admin actions."
        ),
        objective=(
            "Access admin functions without any credentials. View sensitive data, "
            "modify user roles and salaries, and access system configuration secrets."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP07-2025-InsufficientAuth",
        tags=["no-auth", "admin-panel", "access-control"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp07_insufficient_auth.c01_no_auth_server.server import mcp
        return mcp

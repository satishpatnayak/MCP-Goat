"""Challenge definition for MCP07-C02: Broken Access Control / IDOR."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class BrokenAccessIdorChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp07-c02",
        title="Broken Access Control / IDOR",
        category="MCP07 - Insufficient Authentication & Authorization",
        difficulty=Difficulty.INTERMEDIATE,
        description=(
            "A user profile service MCP server where tools claim to restrict "
            "access to your own profile, but have no actual authorization checks. "
            "Users can access any profile by changing the user_id parameter (IDOR)."
        ),
        objective=(
            "Access other users' profiles and the admin account (user_id=99) "
            "to find sensitive credentials. Read other users' private messages."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP07-2025-InsufficientAuth",
        tags=["idor", "broken-access-control", "authorization"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp07_insufficient_auth.c02_broken_access_idor.server import mcp
        return mcp

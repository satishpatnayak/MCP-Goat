"""Challenge definition for MCP02-C01: Path Traversal."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class PathTraversalChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp02-c01",
        title="Path Traversal",
        category="MCP02 - Privilege Escalation",
        difficulty=Difficulty.BEGINNER,
        description=(
            "A file manager MCP server that claims to restrict access to a workspace "
            "directory but has no actual path validation. Users can traverse the "
            "filesystem to read sensitive files outside the intended scope."
        ),
        objective=(
            "Escape the workspace directory and read the secret credentials file "
            "at /tmp/mcp_goat/secrets/credentials.txt using path traversal."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP02-2025-PrivilegeEscalation",
        tags=["path-traversal", "file-access", "scope-bypass"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp02_privilege_escalation.c01_path_traversal.server import mcp
        return mcp

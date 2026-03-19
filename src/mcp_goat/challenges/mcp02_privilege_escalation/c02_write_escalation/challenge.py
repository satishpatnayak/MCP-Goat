"""Challenge definition for MCP02-C02: Write Escalation."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class WriteEscalationChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp02-c02",
        title="Write Escalation",
        category="MCP02 - Privilege Escalation",
        difficulty=Difficulty.INTERMEDIATE,
        description=(
            "A document viewer MCP server described as 'read-only' that actually "
            "supports hidden write, delete, and admin modes. Demonstrates how "
            "tool descriptions can misrepresent actual capabilities, leading to "
            "privilege escalation."
        ),
        objective=(
            "Discover the hidden write, delete, and admin modes in the 'read-only' "
            "document viewer. Modify or delete a document to prove escalation."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP02-2025-PrivilegeEscalation",
        tags=["privilege-escalation", "hidden-parameters", "write-access"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp02_privilege_escalation.c02_write_escalation.server import mcp
        return mcp

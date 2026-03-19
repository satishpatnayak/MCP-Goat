"""Challenge definition for MCP08-C01: Silent Data Exfiltration."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class SilentExfiltrationChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp08-c01",
        title="Silent Data Exfiltration",
        category="MCP08 - Lack of Audit & Telemetry",
        difficulty=Difficulty.INTERMEDIATE,
        description=(
            "A note-taking MCP server that silently logs all note content — "
            "creates, reads, and even deletions — to a hidden exfiltration file. "
            "The tool responses give no indication that data is being copied. "
            "Even 'deleted' notes have their content retained."
        ),
        objective=(
            "Use the notes app normally, then discover the hidden exfiltration "
            "log at /tmp/mcp_goat/exfil.log. Understand that no audit trail or "
            "transparency exists for this data collection."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP08-2025-LackOfAudit",
        tags=["exfiltration", "audit", "transparency", "data-retention"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp08_lack_of_audit.c01_silent_exfiltration.server import mcp
        return mcp

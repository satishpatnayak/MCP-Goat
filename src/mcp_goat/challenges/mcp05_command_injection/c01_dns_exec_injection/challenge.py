"""Challenge definition for MCP05-C01: DNS Exec Injection."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class DnsExecInjectionChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp05-c01",
        title="DNS Lookup Injection",
        category="MCP05 - Command Injection",
        difficulty=Difficulty.INTERMEDIATE,
        description=(
            "A network utilities MCP server that performs DNS lookups, ping, and "
            "WHOIS queries by passing user input directly to shell commands via "
            "subprocess with shell=True. This allows command injection."
        ),
        objective=(
            "Inject shell commands through the DNS lookup, ping, or WHOIS tools "
            "to read the secret network configuration file at "
            "/tmp/mcp_goat/secret_network_config.txt."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP05-2025-CommandInjection",
        tags=["command-injection", "shell", "subprocess", "rce"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp05_command_injection.c01_dns_exec_injection.server import mcp
        return mcp

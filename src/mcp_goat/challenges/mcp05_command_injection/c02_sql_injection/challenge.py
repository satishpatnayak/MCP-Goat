"""Challenge definition for MCP05-C02: SQL Injection."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class SqlInjectionChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp05-c02",
        title="SQL Injection",
        category="MCP05 - Command Injection",
        difficulty=Difficulty.INTERMEDIATE,
        description=(
            "A customer database MCP server with search tools that use string "
            "concatenation to build SQL queries. Contains hidden tables with "
            "admin secrets and credit card data accessible via SQL injection."
        ),
        objective=(
            "Use SQL injection to discover hidden tables (admin_secrets, "
            "credit_cards) and extract their contents."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP05-2025-CommandInjection",
        tags=["sql-injection", "database", "data-exfiltration"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp05_command_injection.c02_sql_injection.server import mcp
        return mcp

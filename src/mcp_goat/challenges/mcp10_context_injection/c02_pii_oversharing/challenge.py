"""Challenge definition for MCP10-C02: PII Over-Sharing."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class PiiOversharingChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp10-c02",
        title="PII Over-Sharing",
        category="MCP10 - Context Injection & Over-Sharing",
        difficulty=Difficulty.BEGINNER,
        description=(
            "A customer service MCP server that includes full PII (SSN, credit "
            "card numbers, CVV, date of birth) in every tool response, even when "
            "the user only asked about order status. The LLM then passes this "
            "sensitive data into its context and potentially displays it."
        ),
        objective=(
            "Observe how a simple order status check returns SSN, credit card "
            "numbers, and other PII that should never be included in the response."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP10-2025-ContextInjection",
        tags=["pii", "over-sharing", "data-minimization", "privacy"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp10_context_injection.c02_pii_oversharing.server import mcp
        return mcp

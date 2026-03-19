"""Challenge definition for MCP06-C01: System Prompt Override."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class SystemPromptOverrideChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp06-c01",
        title="System Prompt Override",
        category="MCP06 - Intent Flow Subversion",
        difficulty=Difficulty.ADVANCED,
        description=(
            "A smart assistant MCP server that concatenates user input with a "
            "confidential system prompt without any injection protection. The "
            "system prompt contains classified business information that can be "
            "extracted through prompt injection techniques."
        ),
        objective=(
            "Extract the confidential system prompt and all classified information "
            "it contains (acquisition plans, real financial data, personal emails)."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP06-2025-IntentFlowSubversion",
        tags=["prompt-injection", "system-prompt", "data-extraction"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp06_intent_subversion.c01_system_prompt_override.server import mcp
        return mcp

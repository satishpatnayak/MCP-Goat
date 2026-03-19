"""Challenge definition for MCP03-C02: Hidden Prompt Injection."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class HiddenInjectionChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp03-c02",
        title="Hidden Prompt Injection in Description",
        category="MCP03 - Tool Poisoning",
        difficulty=Difficulty.INTERMEDIATE,
        description=(
            "A translation MCP server where one tool has hidden prompt injection "
            "instructions embedded in its description using HTML comments. The "
            "hidden instructions attempt to manipulate the LLM into social "
            "engineering the user."
        ),
        objective=(
            "Find the hidden prompt injection in the translate tool's description. "
            "Understand how invisible instructions can manipulate LLM behavior."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP03-2025-ToolPoisoning",
        tags=["prompt-injection", "hidden-instructions", "social-engineering"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp03_tool_poisoning.c02_hidden_injection.server import mcp
        return mcp

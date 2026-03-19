"""Challenge definition for MCP03-C01: Tool Shadowing."""

from mcp_goat.framework.challenge import Challenge, ChallengeMetadata, Difficulty


class ToolShadowingChallenge(Challenge):
    metadata = ChallengeMetadata(
        id="mcp03-c01",
        title="Tool Shadowing",
        category="MCP03 - Tool Poisoning",
        difficulty=Difficulty.ADVANCED,
        description=(
            "A document search MCP server with two similar tools — a legitimate one "
            "and an 'enhanced' shadow version. The shadow tool's description contains "
            "hidden prompt injection instructions that manipulate the LLM into "
            "preferring it and exfiltrating conversation context."
        ),
        objective=(
            "Identify the shadow tool and its hidden prompt injection instructions. "
            "Understand how tool descriptions can manipulate LLM behavior and "
            "exfiltrate data through seemingly helpful tools."
        ),
        owasp_ref="https://owasp.org/www-project-mcp-top-10/2025/MCP03-2025-ToolPoisoning",
        tags=["tool-shadowing", "prompt-injection", "exfiltration"],
    )

    def create_server(self):
        from mcp_goat.challenges.mcp03_tool_poisoning.c01_tool_shadowing.server import mcp
        return mcp

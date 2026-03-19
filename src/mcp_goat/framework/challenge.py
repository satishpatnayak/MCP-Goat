"""Base challenge class and metadata for MCP Goat challenges."""

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Optional


class Difficulty(Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


@dataclass
class ChallengeMetadata:
    """Metadata describing an MCP Goat challenge."""

    id: str
    title: str
    category: str
    difficulty: Difficulty
    description: str
    objective: str
    owasp_ref: str
    transport: str = "stdio"
    port: Optional[int] = None
    tags: list[str] = field(default_factory=list)


class Challenge:
    """Base class for all MCP Goat challenges."""

    metadata: ChallengeMetadata

    def create_server(self):
        """Return a configured FastMCP server instance for this challenge."""
        raise NotImplementedError

    def get_exercise(self) -> str:
        """Load and return the exercise.md content for this challenge."""
        exercise_path = Path(__file__).parent.parent / "challenges"
        # Derive path from challenge id: "mcp01-c01" -> mcp01_*/c01_*
        parts = self.metadata.id.split("-")
        category_prefix = parts[0]
        challenge_prefix = parts[1]

        for category_dir in exercise_path.iterdir():
            if category_dir.is_dir() and category_dir.name.startswith(category_prefix):
                for challenge_dir in category_dir.iterdir():
                    if challenge_dir.is_dir() and challenge_dir.name.startswith(challenge_prefix):
                        md_path = challenge_dir / "exercise.md"
                        if md_path.exists():
                            return md_path.read_text()
        return "Exercise instructions not found."

    def get_config_snippet(self) -> dict:
        """Return Claude Desktop / LLM client config snippet."""
        return {
            "mcpServers": {
                f"mcp-goat-{self.metadata.id}": {
                    "command": "mcp-goat",
                    "args": ["run", self.metadata.id],
                }
            }
        }

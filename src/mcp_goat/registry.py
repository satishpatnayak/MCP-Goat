"""Challenge auto-discovery and registry."""

import importlib
from pathlib import Path

from mcp_goat.framework.challenge import Challenge, Difficulty


class ChallengeRegistry:
    """Discovers and stores all available challenges."""

    def __init__(self):
        self._challenges: dict[str, Challenge] = {}

    def discover(self):
        """Walk the challenges package tree and register all Challenge subclasses."""
        challenges_dir = Path(__file__).parent / "challenges"

        for category_dir in sorted(challenges_dir.iterdir()):
            if not category_dir.is_dir() or category_dir.name.startswith("_"):
                continue

            for challenge_dir in sorted(category_dir.iterdir()):
                if not challenge_dir.is_dir() or challenge_dir.name.startswith("_"):
                    continue

                challenge_module_path = challenge_dir / "challenge.py"
                if not challenge_module_path.exists():
                    continue

                module_name = (
                    f"mcp_goat.challenges.{category_dir.name}"
                    f".{challenge_dir.name}.challenge"
                )

                try:
                    module = importlib.import_module(module_name)
                except Exception:
                    continue

                for attr_name in dir(module):
                    obj = getattr(module, attr_name)
                    if (
                        isinstance(obj, type)
                        and issubclass(obj, Challenge)
                        and obj is not Challenge
                    ):
                        try:
                            instance = obj()
                            self._challenges[instance.metadata.id] = instance
                        except Exception:
                            continue

    def list_all(self) -> list[Challenge]:
        """Return all challenges sorted by ID."""
        return sorted(self._challenges.values(), key=lambda c: c.metadata.id)

    def list_by_category(self, category_prefix: str) -> list[Challenge]:
        """Return challenges matching a category prefix (e.g. 'mcp01')."""
        prefix = category_prefix.lower()
        return [
            c for c in self.list_all()
            if c.metadata.id.lower().startswith(prefix)
        ]

    def list_by_difficulty(self, difficulty: Difficulty) -> list[Challenge]:
        """Return challenges matching a difficulty level."""
        return [
            c for c in self.list_all()
            if c.metadata.difficulty == difficulty
        ]

    def get(self, challenge_id: str) -> Challenge | None:
        """Get a challenge by ID."""
        return self._challenges.get(challenge_id)


# Global registry instance
registry = ChallengeRegistry()

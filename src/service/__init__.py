"""Service layer - business logic and game rules."""

from .game import GameService
from .rules import WinCondition, Direction

__all__ = ["GameService", "WinCondition", "Direction"]

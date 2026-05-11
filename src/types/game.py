from dataclasses import dataclass

from src.types.player import PlayerColor


@dataclass(frozen=True)
class Player:
    color: PlayerColor
    name: str

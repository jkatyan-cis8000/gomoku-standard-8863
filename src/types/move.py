from dataclasses import dataclass

from src.types.player import PlayerColor
from src.types.board import Position


@dataclass(frozen=True)
class Move:
    player: PlayerColor
    position: Position

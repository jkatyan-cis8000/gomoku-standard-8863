from dataclasses import dataclass

from src.types.player import PlayerColor


@dataclass(frozen=True)
class Position:
    row: int
    col: int


Cell = PlayerColor | None


@dataclass(frozen=True)
class Board:
    cells: list[list[Cell]]
    size: int

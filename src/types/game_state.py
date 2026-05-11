from dataclasses import dataclass

from src.types.board import Board, Cell
from src.types.move import Move
from src.types.player import PlayerColor


@dataclass
class GameState:
    board: Board
    current_player: PlayerColor
    moves: list[Move]
    winner: PlayerColor | None

    @property
    def is_game_over(self) -> bool:
        return self.winner is not None

    @property
    def next_player(self) -> PlayerColor:
        return (
            PlayerColor.BLACK
            if self.current_player == PlayerColor.WHITE
            else PlayerColor.WHITE
        )

"""Game rules and win condition checking."""

from enum import Enum
from typing import Optional

from src.config.board import BOARD_SIZE
from src.config.win_condition import WIN_CONDITION
from src.types.board import Board, Cell, Position
from src.types.move import Move
from src.types.player import PlayerColor


class Direction(Enum):
    """Direction for checking win conditions."""

    HORIZONTAL = (1, 0)
    VERTICAL = (0, 1)
    DIAGONAL_RIGHT = (1, 1)
    DIAGONAL_LEFT = (1, -1)


class WinCondition:
    """Check if a move results in a win."""

    @staticmethod
    def check_win(board: Board, last_move: Move) -> Optional[PlayerColor]:
        """Check if the last move created a winning line."""
        cell = board.cells[last_move.position.row][last_move.position.col]
        if cell is None:
            return None

        for direction in Direction:
            if WinCondition._check_direction(board, last_move.position, cell, direction):
                return cell
        return None

    @staticmethod
    def _check_direction(
        board: Board,
        position: Position,
        cell: Cell,
        direction: Direction,
    ) -> bool:
        """Check for winning line in a specific direction."""
        dx, dy = direction.value
        count = 1

        # Check forward
        for i in range(1, WIN_CONDITION):
            row = position.row + dy * i
            col = position.col + dx * i
            if 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE:
                if board.cells[row][col] == cell:
                    count += 1
                else:
                    break
            else:
                break

        # Check backward
        for i in range(1, WIN_CONDITION):
            row = position.row - dy * i
            col = position.col - dx * i
            if 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE:
                if board.cells[row][col] == cell:
                    count += 1
                else:
                    break
            else:
                break

        return count >= WIN_CONDITION

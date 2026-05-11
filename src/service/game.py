"""Game service for managing game state and moves."""

from typing import Optional

from src.config.board import BOARD_SIZE, WIN_CONDITION
from src.providers.file_io import FileIO
from src.repo.game import GameRepository
from src.service.rules import WinCondition
from src.types.board import Board, Cell
from src.types.game_state import GameState
from src.types.move import Move
from src.types.player import PlayerColor


class GameService:
    """Service for managing game logic and state."""

    def __init__(
        self,
        file_io: Optional[FileIO] = None,
        repo: Optional[GameRepository] = None,
    ):
        self._file_io = file_io or FileIO
        self._repo = repo or GameRepository(self._file_io)
        self._current_state: GameState = GameState(
            board=Board(),
            current_player=PlayerColor.BLACK,
            moves=[],
            winner=None,
        )

    @property
    def state(self) -> GameState:
        """Get current game state."""
        return self._current_state

    def start_new_game(self) -> None:
        """Start a new game with fresh board."""
        self._current_state = GameState(
            board=Board(),
            current_player=PlayerColor.BLACK,
            moves=[],
            winner=None,
        )

    def load_game(self, filename: str) -> bool:
        """Load game state from file."""
        state = self._repo.load(filename)
        if state:
            self._current_state = state
            return True
        return False

    def save_game(self, filename: str) -> bool:
        """Save current game state to file."""
        return self._repo.save(filename, self._current_state)

    def make_move(self, x: int, y: int) -> tuple[bool, Optional[PlayerColor]]:
        """Attempt to make a move at position (x, y)."""
        if self._current_state.game_status != "active":
            return (False, None)

        if not self._is_valid_position(x, y):
            return (False, None)

        if self._current_state.board.board[y][x] != Cell.EMPTY:
            return (False, None)

        move = Move(
            position=(x, y),
            player=self._current_state.current_player,
        )

        self._current_state.board.board[y][x] = Cell(
            color=self._current_state.current_player.color,
        )
        self._current_state.move_history.append(move)
        self._current_state.current_player = Player(
            PlayerColor.WHITE
            if self._current_state.current_player.color == PlayerColor.BLACK
            else PlayerColor.BLACK,
        )

        winner = WinCondition.check_win(self._current_state.board, move)
        if winner:
            self._current_state.game_status = "finished"
            return (True, winner)

        if len(self._current_state.move_history) >= BOARD_SIZE * BOARD_SIZE:
            self._current_state.game_status = "draw"
            return (True, None)

        return (True, None)

    def _is_valid_position(self, x: int, y: int) -> bool:
        """Check if position is within board bounds."""
        return 0 <= x < BOARD_SIZE and 0 <= y < BOARD_SIZE

    def get_valid_moves(self) -> list[tuple[int, int]]:
        """Get list of valid move positions."""
        moves = []
        for y in range(BOARD_SIZE):
            for x in range(BOARD_SIZE):
                if self._current_state.board.board[y][x] == Cell.EMPTY:
                    moves.append((x, y))
        return moves

    def undo_move(self) -> bool:
        """Undo the last move."""
        if not self._current_state.move_history:
            return False

        last_move = self._current_state.move_history.pop()
        x, y = last_move.position
        self._current_state.board.board[y][x] = Cell.EMPTY
        self._current_state.current_player = last_move.player
        self._current_state.game_status = "active"
        return True

import json

from src.config.__init__ import BOARD_SIZE
from src.providers.__init__ import FileIO
from src.types.__init__ import (
    Board,
    Cell,
    GameState,
    Move,
    Player,
    PlayerColor,
    Position,
)


class GameRepository:
    def __init__(self, base_path: str = "games"):
        self.base_path = base_path
        self.file_io = FileIO

    def _get_path(self, game_id: str) -> str:
        return f"{self.base_path}/{game_id}.json"

    def save(self, game_state: GameState, game_id: str) -> None:
        data = self._serialize(game_state)
        self.file_io.write_json(self._get_path(game_id), data)

    def load(self, game_id: str) -> GameState:
        data = self.file_io.read_json(self._get_path(game_id))
        return self._deserialize(data)

    def exists(self, game_id: str) -> bool:
        try:
            self.file_io.read_json(self._get_path(game_id))
            return True
        except FileNotFoundError:
            return False

    def delete(self, game_id: str) -> None:
        path = self._get_path(game_id)
        try:
            self.file_io.write_string(path, "")
        except FileNotFoundError:
            pass

    def _serialize(self, state: GameState) -> dict:
        board_data = []
        for row in state.board.cells:
            board_data.append(
                [cell.value if cell else None for cell in row]
            )
        return {
            "board": board_data,
            "current_player": state.current_player.value,
            "moves": [
                {
                    "player": move.player.value,
                    "row": move.position.row,
                    "col": move.position.col,
                }
                for move in state.moves
            ],
            "winner": state.winner.value if state.winner else None,
        }

    def _deserialize(self, data: dict) -> GameState:
        board_size = len(data["board"])
        board = Board(
            cells=[
                [
                    PlayerColor(cell_value) if cell_value else None
                    for cell_value in row
                ]
                for row in data["board"]
            ],
            size=board_size,
        )
        moves = [
            Move(
                player=PlayerColor(move["player"]),
                position=Position(row=move["row"], col=move["col"]),
            )
            for move in data["moves"]
        ]
        return GameState(
            board=board,
            current_player=PlayerColor(data["current_player"]),
            moves=moves,
            winner=(
                PlayerColor(data["winner"]) if data["winner"] else None
            ),
        )

"""CLI interface for user input and output."""

from typing import Optional

from src.service.game import GameService
from src.types.player import PlayerColor
from src.ui.display import Display


class CLI:
    """Command-line interface for Gomoku game."""

    def __init__(self, game_service: GameService):
        self._game_service = game_service
        self._display = Display()

    def run(self) -> None:
        """Run the main game loop."""
        print("Welcome to Gomoku!")
        print("Enter moves as 'x,y' coordinates (0-14).")
        print("Commands: 'save <filename>', 'load <filename>', 'quit'")
        print()

        self._display.show_board(self._game_service.state.board)

        while self._game_service.state.game_status == "active":
            player = self._game_service.state.current_player
            move_input = input(f"Player {player.color.value}, enter your move: ").strip()

            if move_input.lower() == "quit":
                print("Game quit.")
                break

            if move_input.lower().startswith("save "):
                filename = move_input[5:].strip()
                if self._game_service.save_game(filename):
                    print(f"Game saved to {filename}")
                else:
                    print("Failed to save game")
                continue

            if move_input.lower().startswith("load "):
                filename = move_input[5:].strip()
                if self._game_service.load_game(filename):
                    print(f"Game loaded from {filename}")
                    self._display.show_board(self._game_service.state.board)
                else:
                    print("Failed to load game")
                continue

            move = self._parse_move(move_input)
            if move is None:
                print("Invalid input. Enter 'x,y' coordinates.")
                continue

            success, winner = self._game_service.make_move(move[0], move[1])
            if not success:
                print("Invalid move. Try again.")
                continue

            self._display.show_board(self._game_service.state.board)

            if winner:
                print(f"Player {winner} wins!")
                break

            if self._game_service.state.game_status == "draw":
                print("Game ended in a draw!")
                break

    def _parse_move(self, input_str: str) -> Optional[tuple[int, int]]:
        """Parse move input string to (x, y) tuple."""
        try:
            parts = input_str.split(",")
            if len(parts) != 2:
                return None
            x = int(parts[0].strip())
            y = int(parts[1].strip())
            return (x, y)
        except ValueError:
            return None

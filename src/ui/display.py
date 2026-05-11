"""Board display and rendering."""

from src.types.board import Board


class Display:
    """Display board state to console."""

    def __init__(self):
        self._empty_cell = "."

    def show_board(self, board: Board) -> None:
        """Render the board to console."""
        size = len(board.board)

        print()
        print("  " + " ".join(f"{i:2d}" for i in range(size)))

        for y, row in enumerate(board.board):
            print(f"{y:2d}", end="")
            for cell in row:
                if cell.color == "black":
                    print(" X", end="")
                elif cell.color == "white":
                    print(" O", end="")
                else:
                    print(f" {self._empty_cell}", end="")
            print()
        print()

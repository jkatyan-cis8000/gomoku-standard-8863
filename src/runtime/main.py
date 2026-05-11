"""Runtime layer - main entry point."""

from src.service.game import GameService
from src.ui.cli import CLI


def main() -> None:
    """Application entry point."""
    game_service = GameService()
    cli = CLI(game_service)
    game_service.start_new_game()
    cli.run()


if __name__ == "__main__":
    main()

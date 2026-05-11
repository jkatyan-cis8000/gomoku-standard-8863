"""Pure utility functions for input validation and parsing."""


def parse_int(value: str) -> int | None:
    """Parse a string to int, return None if invalid."""
    try:
        return int(value)
    except ValueError:
        return None


def parse_position(value: str) -> tuple[int, int] | None:
    """Parse 'x,y' string to (int, int) tuple, return None if invalid."""
    try:
        parts = value.strip().split(",")
        if len(parts) != 2:
            return None
        x = int(parts[0].strip())
        y = int(parts[1].strip())
        return (x, y)
    except (ValueError, AttributeError):
        return None

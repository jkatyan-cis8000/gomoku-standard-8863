# Architecture

## Overview

This is a layered Gomoku game implementation following a strict architecture where each layer has defined responsibilities and import constraints.

## Layer Responsibilities

| Layer | Responsibility | File Patterns |
|-------|---------------|---------------|
| `types` | Pure type definitions | `__init__.py`, `board.py`, `game.py`, `player.py` |
| `config` | Constants and settings | `__init__.py`, `board.py`, `game.py` |
| `repo` | Data persistence | `__init__.py`, `game.py` |
| `service` | Business logic | `__init__.py`, `game.py`, `rules.py` |
| `providers` | Cross-cutting utilities | `__init__.py`, `file_io.py` |
| `utils` | Pure helpers | `__init__.py`, `validation.py` |
| `runtime` | Orchestration | `__init__.py`, `main.py` |
| `ui` | User interface | `__init__.py`, `cli.py`, `display.py` |

## Module Details

### `src/types/`
- `board.py`: `Board`, `Cell`, `Position` types
- `game.py`: `GameState`, `Move`, `Player` types
- `player.py`: `PlayerColor` enum

### `src/config/`
- `board.py`: `BOARD_SIZE`, `WIN_CONDITION`
- `game.py`: `GAME_NAME`, `VERSION`

### `src/repo/`
- `game.py`: `GameRepository` - save/load game state

### `src/service/`
- `game.py`: `GameService` - game logic, win checking
- `rules.py`: `WinCondition`, `Direction` enum

### `src/providers/`
- `file_io.py`: File operations helper

### `src/utils/`
- `validation.py`: Input validation helpers

### `src/runtime/`
- `main.py`: Application entry point

### `src/ui/`
- `cli.py`: Command-line interface
- `display.py`: Board rendering

## Import Rules

Each layer may only import from its allowed layers:
- `types`: only `types`
- `config`: only `types`, `config`
- `repo`: only `types`, `config`, `repo`
- `service`: only `types`, `config`, `repo`, `providers`, `service`
- `providers`: only `types`, `config`, `utils`, `providers`
- `utils`: only `utils`
- `runtime`: only `types`, `config`, `repo`, `service`, `providers`, `runtime`
- `ui`: only `types`, `config`, `service`, `runtime`, `providers`, `ui`

## Entry Point

`src/runtime/main.py` is the application entry point. It wires all components together following the dependency chain.

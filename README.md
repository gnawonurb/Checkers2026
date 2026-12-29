# Checkers2026

[![Python](https://img.shields.io/badge/python-3.12%2B-blue)](https://www.python.org/)
[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-yellow.svg)](LICENSE)

A checkers engine in a single `main.py` (about 5 KB with the self-play
demo; the engine core is about 4 KB). Standard library only, fully
deterministic — no wall clock, no randomness — so every game replays
exactly.

## How it plays

- Bitboard move generation (English draughts): compulsory captures, free
  choice among captures, multi-jumps, crowning ends the move.
- Negamax alpha-beta with a transposition table, killer-move ordering and
  capture-only quiescence.
- Iterative deepening to a fixed node budget per move (30k nodes in the
  opening, tapering as the game goes on; override with `CHECKERS_NODES`).
- Evaluation: material (man 100, king 175) + piece-square tables + a
  trade/endgame term.

## Run

Self-play demo — the engine plays both sides and prints the game:

```sh
python3 main.py --selfplay
CHECKERS_NODES=3000 python3 main.py --selfplay   # faster, weaker
```

Or drive it from an environment server:

```sh
CHECKERS_ENV_URL=http://localhost:8080 python3 main.py
```

The engine POSTs JSON to `$CHECKERS_ENV_URL/game` to start a game, then
answers each `your_move` state by POSTing `{"game": ..., "move": ...}` to
`/move` (and `/resign` if a move is rejected). A state carries `status`
(`your_move` or `done`), `game`, `position` — 32 square characters
(`b`/`B`/`w`/`W`/`.`), side to move (`b`/`w`) and quiet-move count,
space-separated — and `legal_moves` in coordinate form (`g3f4`, multi-jumps
concatenated).

## License

MITNC-1.0 — see [LICENSE](LICENSE).

# Checkers2026

[![make.fun](https://img.shields.io/badge/make.fun-tiny--checkers--01-blue)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Python](https://img.shields.io/badge/python-3.12%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A checkers engine in a single `main.py` of 4,062 bytes — an entry for the
make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201)
("The strongest checkers engine in 4 KB of Python").

## How it plays

- Bitboard move generation (English draughts, OpenSpiel dialect): compulsory
  captures, free choice among captures, multi-jumps, crowning ends the move.
- Negamax alpha-beta with a transposition table, killer-move ordering and
  capture-only quiescence.
- Iterative deepening to a fixed node budget (no wall clock, no randomness),
  so play is fully deterministic and replayable.
- Evaluation: material (man 100, king 175) + piece-square tables + a
  trade/endgame term.

## Local results

Practice trials against the house ladder (local env server, trial-0/1/2):

| version | Elo |
| ------- | --- |
| warm transposition table | 808–902 |
| cold transposition table (per move) | 939–951 |
| cold table, killers only (this build) | 948–956 |

Measured ~50k nodes/sec on the build machine; depth 8–9 in the opening,
depth 7–8 late in a trial.

## Run

The entry is driven by the make.fun environment (`MAKEFUN_ENV_URL`).
It reads no other files and uses only the Python standard library.

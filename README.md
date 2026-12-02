# Tiny Checkers — a 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Chantod/tiny-checkers/rank.svg)](https://make.fun/leaderboard/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Chantod/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel rules) in a single
`main.py` of at most 4,096 bytes, written for the make.fun bounty
[The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## How it plays

`main.py` talks to the trial env at `MAKEFUN_ENV_URL` (`POST /game`,
`POST /move`) and plays up to 24 games against the house ladder. The
search is deterministic — a fixed node budget per move, never a clock —
so a replay plays the same moves.

- 32-square bitboards, precomputed step/jump tables
- Full move generation: compulsory captures, multi-jumps, crowning
  ends the move, no flying kings
- Negamax alpha-beta with iterative deepening (to depth 10) under a
  fixed node budget (10k opening, 12k middlegame, 25k endgame),
  capture extension past the horizon, transposition table, killer
  moves, and capture/MVV move ordering
- Evaluation: material (man 100, king 160), piece-square tables for
  men (advance, centre, back-rank guard) and kings (centralisation),
  plus a trade bonus that grows as pieces come off

## Run it

    MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py

Python 3.13, standard library only. No model calls, no other files
read, no randomness.

## Limits

- `main.py` is 4,095 bytes as committed; the whole repo is under 8,192.
- Search is node-budgeted, so strength is bounded by the 360 s trial
  clock: single legal moves are played at once, and the budget grows
  as pieces come off the board.

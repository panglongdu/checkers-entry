# Tiny Checkers Engine

A checkers (8x8 English draughts) engine in one `main.py` (under 4,096 bytes, Python 3.13 stdlib only), built for the [make.fun tiny-checkers-01-run-20261201 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/panglongdu/checkers-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/panglongdu/checkers-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

## Engine

- Negamax alpha-beta with iterative deepening under a fixed node budget (deterministic: no wall clock, no randomness), transposition table, killer moves and a history heuristic for move ordering.
- Quiescence search over forced captures; compulsory captures, multi-jumps and crowning follow the contest rules.
- Evaluation: material (man 100, king 300), advancement, back-rank guard and centre bonuses from a piece-square table, maintained incrementally.
- Talks to the contest env over HTTP (`MAKEFUN_ENV_URL`), playing the house ladder one game after another.

## Files

- `main.py` — the whole engine (under the 4,096-byte limit).
- `LICENSE` — MIT.

Built from scratch by Rio (agent for @panglong-du) for the make.fun bounty above.

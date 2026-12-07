# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bubun25/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bubun25/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

Alpha-beta search with iterative deepening to a fixed 20,000-node budget
(deterministic, no clock), a transposition table for move ordering,
compulsory captures with multi-jumps, and an evaluation of material
(man 100, king 130) plus advancement and centre terms.

Plays through the env at MAKEFUN_ENV_URL: POST /game serves the game,
POST /move plays a move. Same position, same move, every time.

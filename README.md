# Tiny Checkers

A checkers engine in under 4 KB of Python for the make.fun bounty.

Alpha-beta search with iterative deepening to a fixed 20,000-node budget
(deterministic, no clock), a transposition table for move ordering,
compulsory captures with multi-jumps, and an evaluation of material
(man 100, king 130) plus advancement and centre terms.

Plays through the env at MAKEFUN_ENV_URL: POST /game serves the game,
POST /move plays a move. Same position, same move, every time.

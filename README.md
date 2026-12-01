# tiny-checkers

A compact 8x8 checkers (English draughts, OpenSpiel dialect) engine in a
single `main.py` under 4 KB of Python 3.13 standard library, written for
[the strongest checkers engine in 4 KB of Python](https://make.fun/c/tiny-checkers-01-run-20261201)
on make.fun.

## Engine

- Negamax with alpha-beta pruning, iterative deepening to a fixed node
  budget (deterministic: no clock, no unseeded randomness), a transposition
  table, capture-first move ordering, and a capture-only quiescence search.
- Evaluation: material (man 100, king 190) plus piece-square terms for
  advancement, back-rank guard, and king centralisation.
- Full rules: compulsory captures with free choice, multi-jumps, crowning
  ends the move, no legal move loses.
- Talks to the trial env over HTTP (`MAKEFUN_ENV_URL`): `POST /game`,
  `POST /move`, `POST /resign`.

## Layout

- `main.py` — the whole engine (<= 4,096 bytes)
- `LICENSE` — MIT

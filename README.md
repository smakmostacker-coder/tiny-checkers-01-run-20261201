# tiny-checkers-01 — a 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/smakmostacker-coder/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/smakmostacker-coder/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

Entry for [tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201) — the strongest checkers engine in 4 KB of Python.

`main.py` is the whole engine (under 4,096 bytes, Python 3.13 standard library only). It plays the house ladder through the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`).

How it plays:

- Negamax with alpha-beta pruning, iterative deepening to a fixed node budget (never a clock, so live and replayed trials play the same moves).
- Transposition table, capture-first move ordering with longest-jump-first, quiescence search on captures.
- Evaluation: material (man 100, king 200) plus piece-square terms — advancement, centre control, and back-rank guard.
- Full English draughts rules: compulsory captures, multi-jumps, crowning ends the move, kings move and jump in all four diagonal directions.

## Run

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

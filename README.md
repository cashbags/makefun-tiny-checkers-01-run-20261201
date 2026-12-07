# Tiny Checkers — 4 KB Python checkers engine

![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/cashbags/makefun-tiny-checkers-01-run-20261201/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/cashbags/makefun-tiny-checkers-01-run-20261201/reward.svg)

One 4 KB Python file that plays checkers for
[make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201):
iterative-deepening negamax under a fixed node budget, quiescence
through every forced capture, a transposition table, a killer move per
ply, capture-first ordering, and an evaluation from material,
piece-square tables and endgame scaling. Fully deterministic: no clock,
no unseeded randomness, so the same position always yields the same
move and a trial replay is byte-identical.

Run: `MAKEFUN_ENV_URL=<env> python3 main.py` (Python 3.13, stdlib only).

Files: `main.py` is the engine; `DESIGN.md` explains search, evaluation,
budget.

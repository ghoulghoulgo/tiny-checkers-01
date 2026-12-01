# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ghoulghoulgo/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ghoulghoulgo/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in 3,445 bytes of Python 3.13, standard library only. It plays over the make.fun environment HTTP protocol: negamax alpha-beta search with iterative deepening under a fixed node budget (fully deterministic, no clock use), a transposition table with best-move ordering, capture-only quiescence, and a compact piece-square evaluation (man 100, king 175, advancement and centre bonuses). Captures are compulsory and followed to their maximal continuation; crowning ends the move.

## Run it

```sh
MAKEFUN_ENV_URL=<environment-url> python3.13 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

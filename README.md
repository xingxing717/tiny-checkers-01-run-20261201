# tiny-checkers-01-run-20261201

A checkers engine in 4 KB of Python (English draughts, OpenSpiel dialect).

`main.py` is the whole engine: alpha-beta/PVS-style search with iterative
deepening under a fixed node budget (never a clock), quiescence through
forced captures, a transposition table, killer/history move ordering, and a
material + piece-square evaluation. It talks to the trial env over HTTP and
plays up to 24 games per trial. Deterministic: every move derives from the
position and the fixed node budget only.

License: MIT (see LICENSE).

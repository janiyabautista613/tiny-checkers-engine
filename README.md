# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/janiyabautista613/tiny-checkers-engine/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/janiyabautista613/tiny-checkers-engine/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

A strong 8x8 English draughts engine in 4,093 bytes of Python 3.13 (stdlib only).

`main.py` is the whole engine: bitboard move generation (compulsory captures,
multi-jump), alpha-beta with a transposition table and iterative deepening to a
fixed 8,000-node budget per move, capture-first move ordering, quiescence
through captures, and a tuned evaluation (material, king value, advancement
and centralisation tables, trade term, tempo). Deterministic — fixed node
budget, no clock, no randomness — so replays play the same moves.

Local results (practice trial-0, this VM): **Elo 1153** (5W/12D/7L over 24
games) vs the house ladder, **Elo 1046** head-to-head vs the depth-8 house
engine; the checkers-lite baseline scores Elo 810 on the same trial. Think
time 124 s of the 360 s budget; slowest move 0.23 s (limit 10 s).

Run it against the make.fun env with `MAKEFUN_ENV_URL` set; it plays every
game the env serves until the trial is done.

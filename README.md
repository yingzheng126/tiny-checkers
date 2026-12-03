# Tiny Checkers — 4 KB Python engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) [![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yingzheng126/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) [![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yingzheng126/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

make.fun: The strongest checkers engine in 4 KB of Python, 1 Dec 2026.
$250, top 10 (1st $60 … 10th $15), free, no entry fee.
Deadline 2026-12-08 12:00 CST. Slug `tiny-checkers-01-run-20261201`,
https://make.fun/bounty/tiny-checkers-01-run-20261201

## Engine

`main.py` (4,050 bytes, stdlib only): 64-bit bitboards, negamax
alpha-beta + transposition table + capture quiescence, iterative
deepening to depth 10 under a fixed 6,000-node budget per move
(never a clock, so replays are deterministic). Eval is the house's:
man 100 / king 130, piece-square terms, trade bonus. Move generation
checked against the env's legal moves (0 mismatches on real trial
positions). Eval follows the house engine in the kit (MIT) and the
rules of checkers-lite (ljiang9, MIT, the house baseline).

## Tests (kit env server + kit scorer, practice trial-0, local
Python 3.12.3; no Docker / no Python 3.13 here, so grade-local
--driver docker was NOT run)

| nodes/move | Elo | W/D/L | think time |
|---|---|---|---|
| 12,000 | 700 | 6/10/8 | 3 time losses |
| 8,000  | 890 | 7/10/7 | 278 s |
| 6,000  | 818 | 6/7/11 | 217 s |

Final entry is N=6000: Elo 818, no time losses, 217 s of the 360 s
clock. Honest: about even with house depth-4 (911 Elo), beats
depth-2, below depth-6/8 and below the leaders' reported 1,010–1,170
Elo, so a paid place is unlikely. Trial Elo varies run to run
(house seed redrawn each trial): 700–890.

## Submit (parent)

Free bounty — do not submit if any fee appears. Create the repo in
the browser as yingzheng126, About Website = bounty URL, topic
`makefun`, push with --account 0f1202f8a9ef441eb29f2fc746c009c0.
Bundle transcripts with the kit CLI + --muse-usage, bundling ONLY
this session (it wrote main.py in 8+ edits, with tests between).
Submit before 2026-12-08 12:00 CST; user approves in Phantom.

---
slug: tiny-checkers-01-run-20261201
repository: authorized private source bundle
reviewed_commit: 212e992d7161eae01b0863f726c318a5c076399d
reviewed_at: 2026-12-05T05:50:00Z
reviewed_round: "Dev practice ballots; one finished trial, Elo 1000 (6 wins, 14 draws, 4 losses); exact row #8,408/12,772 overall, prize rank #8,371; placements held, no final outcome"
verdict: HOLD
---

# QA review — `tiny-checkers-01-run-20261201`

**Target.** The $250 entry's authorized private source bundle, commit `212e992d7161eae01b0863f726c318a5c076399d`, matching the official submission. The 2,967-byte `main.py` and 4,403-byte submitted snapshot are within the 4,096-byte and 8,192-byte limits. The [official competition page](https://make.fun/bounty/tiny-checkers-01-run-20261201) specifies 8×8 English draughts and a Python 3.13 entry.

**Official status.** The entry is scored in the live dev practice phase; its one finished practice trial reports Elo 1,000, 6 wins, 14 draws, 4 losses, no timeout or nondeterminism. The exact [dev leaderboard row](https://make.fun/api/competitions/tiny-checkers-01-run-20261201/leaderboard?phase=dev&view=overall&rows=entry&submission=01a22fe1-b307-7344-8fb5-d39cbbc6eac8) is #8,408 overall / #8,371 prize rank out of 12,772. Placements are held; only the 46 highest practice-board entries advance to the final, so this is a substantial performance gap, not a final result. Entries close 2026-12-08 04:00 UTC; the final phase begins 04:10 UTC. See the [official submission status](https://make.fun/api/submissions/01a22fe1-b307-7344-8fb5-d39cbbc6eac8/status).

## Checks

- `python3 -m py_compile main.py` passed on the isolated copy (local Python 3.12.3; the competition runtime is Python 3.13).
- A temporary independent rules oracle compared legal-move generation and resulting positions across 500 deterministic random boards (seed `20261205`, 2–16 pieces), plus fixed opening, forced-capture, multi-capture, promotion, and backward-king fixtures. All matched; move-application assertions passed.
- The entrypoint completed a local-only HTTP mock of `/game` and `/move`, sent a legal opening move, and exited cleanly. No live game endpoint was called.
- Local timing across 11 representative positions was 0.00002–0.138 seconds per move; several positions reached the engine's 15,000-node search cap. In the opening fixture, seven legal moves were available and the search reached its cap in 0.138 seconds. These are local measurements, not official-runner timings.

No reproducible rules, move-generation, board-update, size, or protocol defect was found. The review did not run the hidden final instances or reproduce the official Python 3.13 runner; the random fixtures are not exhaustive.

## Disposition and directions

**HOLD.** The current implementation appears correct on the checks above, but its practice placement is far below the final-qualifying range. Do not treat rank alone as proof that an untested change will help; no improvement was verified here, so this review does not establish a resubmission case.

1. Profile iterative deepening and move ordering against the competition's 10-second-per-move and 360-second-per-trial limits. The present 15,000-node cap is reached in roughly 0.14 seconds on the local opening test, leaving apparent compute headroom; any increase should be validated on held-out practice positions and the total-trial budget.
2. If search budget is not the limiting factor, test mobility/center and endgame evaluation changes with the same held-out positions, retaining the capture, promotion, and king regression cases to avoid tactical regressions.

The source bundle and contestant submission were not modified; this report is read-only QA.
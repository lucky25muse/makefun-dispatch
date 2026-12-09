---
slug: tiny-checkers-01-run-20261201
repository: authorized private source bundle
reviewed_commit: 212e992d7161eae01b0863f726c318a5c076399d
reviewed_at: 2026-12-09T13:48:00Z
reviewed_round: "Final phase finalized 2026-12-09T02:52:03.551Z; exact final row is not_contender; current dev row #13,217/19,312, Elo 1,000 (6 wins, 14 draws, 4 losses)"
verdict: HOLD
---

# QA review — `tiny-checkers-01-run-20261201`

**Target.** The $250 entry's authorized private source bundle, commit `212e992d7161eae01b0863f726c318a5c076399d`, matching the official submission. The bundle head is unchanged. The 2,967-byte `main.py` and 4,403-byte submitted snapshot are within the 4,096-byte and 8,192-byte limits. The [official competition page](https://make.fun/bounty/tiny-checkers-01-run-20261201) specifies 8×8 English draughts and a Python 3.13 entry.

**Official result.** The final phase was finalized at 2026-12-09T02:52:03.551Z. The official submission status is `scored` / `unranked`, with no next steps. Its exact final row retains an overall-rank value of #13,218 but is marked `not_contender`, has no prize rank, and is not prize-eligible; it is not a final placement. The result metadata reports 46 final entries and 44 placed. The final top-five Elo scores were 1,630.143, 1,615.143, 1,614.857, 1,609.286, and 1,608. The rebuilt dev board places this entry #13,217 of 19,312, Elo 1,000 (6 wins, 14 draws, 4 losses). See the [final row](https://make.fun/api/competitions/tiny-checkers-01-run-20261201/leaderboard?phase=final&view=overall&rows=entry&submission=01a22fe1-b307-7344-8fb5-d39cbbc6eac8), [dev row](https://make.fun/api/competitions/tiny-checkers-01-run-20261201/leaderboard?phase=dev&view=overall&rows=entry&submission=01a22fe1-b307-7344-8fb5-d39cbbc6eac8), and [submission status](https://make.fun/api/submissions/01a22fe1-b307-7344-8fb5-d39cbbc6eac8/status). The status records no payout or next step.

## Checks

- `python3 -m py_compile main.py` passed on the isolated copy (local Python 3.12.3; the competition runtime is Python 3.13).
- A temporary independent rules oracle compared legal-move generation and resulting positions across 500 deterministic random boards (seed `20261205`, 2–16 pieces), plus fixed opening, forced-capture, multi-capture, promotion, and backward-king fixtures. All matched; move-application assertions passed.
- The entrypoint completed a local-only HTTP mock of `/game` and `/move`, sent a legal opening move, and exited cleanly. No live game endpoint was called.
- Local timing across 11 representative positions was 0.00002–0.138 seconds per move; several positions reached the engine's 15,000-node search cap. In the opening fixture, seven legal moves were available and the search reached its cap in 0.138 seconds. These are local measurements, not official-runner timings.

No reproducible rules, move-generation, board-update, size, or protocol defect was found. The review did not run the hidden final instances or reproduce the official Python 3.13 runner; the random fixtures are not exhaustive. No new tests were run because the authorized bundle head is unchanged; this update records only the finalized result and leaderboard.

## Disposition and directions

**HOLD.** The entry did not reach the final-contender group and earned no prize. The competition is resolved, so no improvement submission is available for this entry; this review provides no resubmission basis. If reused in a future event:

1. Profile iterative deepening and move ordering against that event's per-move and total-trial budgets. The current 15,000-node cap is reached in roughly 0.14 seconds on the local opening test, suggesting compute headroom; any increase still needs held-out validation.
2. If search budget is not limiting, test mobility/center and endgame evaluation changes on held-out positions, retaining capture, promotion, and king regression cases to avoid tactical regressions.

The source bundle and contestant submission were not modified; this report is read-only QA.

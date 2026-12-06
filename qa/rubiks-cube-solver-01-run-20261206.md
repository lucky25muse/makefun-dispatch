---
slug: rubiks-cube-solver-01-run-20261206
repository: lucky25muse/rubiks-cube-solver-01-run-20261206
repo_url: https://github.com/lucky25muse/rubiks-cube-solver-01-run-20261206
reviewed_commit: 998f16e877fb0a7d4c9257560485f61222099261
reviewed_at: 2026-12-06T07:10:00Z
reviewed_round: "Dev round; score 649939, rank 6483/8607; no final outcome"
verdict: HOLD
---

# Rubik's Cube Solver run 20261206 — read-only QA

**Target.** Public $150 entry; clean clone confirms public HEAD `998f16e877fb0a7d4c9257560485f61222099261`. Dev leaderboard **#6483/8,607**, score **649,939** (top 838,982). Closes 2026-12-08 00:00 UTC.

## Verdict: HOLD

No blocker found. Correctness, robustness (§8), determinism, and repo hygiene all check out on this commit; the score gap to the leaders is an optimization question, not a compliance one.

## What was tested (all on 998f16e)

- **Correctness under load.** 40 random 25-move scrambles: all 40 solved, every answer replayed and verified legal; mean 19.2 moves. Total wall 14.9 s, peak RSS 78 MB — far inside the 60 s / 512 MB grader box.
- **§8 hard cap + guaranteed output.** 39/40 cases exhausted the fixed 12M-node budget; worst single case 335 ms, so even all-budget cases cannot time out. With the budget forced down to 50 nodes, every case took the `first:true` fallback and all 40 answers were legal (lengths 19–22): the guaranteed-solution path works as written in `main.ts`.
- **Determinism.** Node-budgeted search, no clock or randomness in the answer path; `main.ts` replays every answer before writing.
- **Hygiene.** No network calls, no secrets, no hardcoded answers (grep over all sources: clean). About/homepage/topics/makefun/LICENSE all present and correct. Vendored cubejs 1.3.2 (MIT) declared in NOTICE.

## Generalization note (not a blocker)

`Cube.fromFacelets` does not validate solvability (parity / orientation sums). An unsolvable input yields an empty answer instead of an error. The platform supplies legal scrambles, so exposure is low; if a hardening pass happens anyway, a solvability check that throws loudly would be the cheap fix.

## Suggested next round

Score is pure search quality: the leaders (838,982) reach shorter mean solutions within the same budget shape. Raising the node budget is bounded by the grader's 60 s wall — the current 12M budget uses ~6 s on the practice set, so there is headroom, but any raise must keep the fallback path (it is what makes the entry §8-safe).

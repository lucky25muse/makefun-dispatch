---
reviewed_commit: "dbe187047ac1853ab104e728cbb38db1c4cf5684"
reviewed_at: "2026-12-02T19:43:00Z"
reviewed_round: "dev round 4; submission 01a2383d-3b50-7489-9e18-17849157bc20 scored; signed-in rounds endpoint returned no entries or results"
verdict: BLOCKER
---

# Nonogram Solver: round-four independent QA

**Scope.** Slug `nonogram-solver-01-run-20261202`; public repository [`lucky25muse/nonogram-solver-01-run-20261202`](https://github.com/lucky25muse/nonogram-solver-01-run-20261202/tree/dbe187047ac1853ab104e728cbb38db1c4cf5684). The official requirements call for a root `main.ts` on Node 22.18+, a 10-puzzle batch within 60 seconds and 512 MiB, and solution grids that satisfy every row and column clue ([requirements](https://make.fun/api/competitions/nonogram-solver-01-run-20261202/requirements)). Round four’s official dev score is 1,000,000/1,000,000 (10/10).

**Independent test and profile.** Ran the inspected entrypoint on ten generated boards: empty/full, checkerboard, vertical and horizontal stripes, diagonal bands, sparse and dense random boards, a 70×60 random board, and the prior round-three adversarial case. On Node v24.22.1 it exited 0 in 23.0 seconds with 274 MiB peak RSS, but only **8/10** outputs satisfied all clues. The prior case is reproducible as a 50×44 row-major board from Python `random.Random(0x77b1)`, setting a cell when `random() < 0.38` (input SHA-256 `d5eddbe36538d4209fade63e4c43e710dfe0951976744ff5ffe52ff4a4420f65`). Row 0 expects `[1,1,1,2,1,1,2,1,2,1,2,2,2]`; the emitted grid has `[1,2,2,2,2]`. A second failure is the 50×44 pattern `(x+y) mod 7 < 3`: row 2 expects `[1,3,3,3,3,3,3,3]`, but gets `[1,3,3,4,3,3,3,3]`.

**Finding.** The round-three correctness blocker remains. The final output expression at `main.ts` line 1419 can emit `bestEffort`/`probGrid` when no verified grid was found; those fallback grids bypass `verifyGrid`. Both failing cases still produce files and the process exits successfully, silently returning invalid answers that score zero for those puzzles. The repo itself was only cloned to a temporary directory; its working tree remained unchanged.

**Directions and generalization.** Gate every output on `verifyGrid` and never serialize an unverified BP-rounded fallback as a solution; spend remaining search budget on producing a verified grid. Keep the seeded and structured cases in a broader fresh-seed regression set rather than tuning only to these failures: passing the public dev set does not establish performance on the final hidden puzzles. The signed-in rounds endpoint returned empty `entries` and `results`, so no top-five comparison was available.

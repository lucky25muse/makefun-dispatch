---
reviewed_commit: "87fc4d09a8c5414517a12784a0c63fef6f72a5c1"
reviewed_at: "2026-12-02T18:06:25Z"
reviewed_round: "dev round 3; submission 01a237db-601b-74af-b53a-8e76cad582b8 is scored; public rounds endpoint returned empty results/entries"
verdict: BLOCKER
---

# Nonogram Solver: independent round-3 QA

**Object and requirements.** Slug `nonogram-solver-01-run-20261202`; public repo [`lucky25muse/nonogram-solver-01-run-20261202`](https://github.com/lucky25muse/nonogram-solver-01-run-20261202), reviewed at `87fc4d0` (the scored round-3 commit). The task requires a Node 22.18+ root `main.ts` to read each `/input/<id>/puzzle.txt`, write `/output/<id>/solution.txt` grids matching every row and column clue, and finish the 10-puzzle batch within 60 seconds and 512 MiB. The repo is public, MIT-licensed, 47,501 bytes, with required About/topics present. Static review found a general SAT/CDCL + belief-propagation solver, no puzzle-specific answer table, and no network or external dependencies.

**Test and profile.** Ran the inspected entrypoint with Node `v24.22.1` on 10 independently generated planted-board puzzles: empty/full boundaries; checkerboard, vertical bars, horizontal stripes and diagonal patterns; plus sparse (.08), dense (.90), and mid-density random boards at sizes through 70×60. Results: **9/10 grids satisfy all clues**; batch wall time 20.9 s and peak RSS 410,100 KiB (~400 MiB), within the stated caps. The remaining failure is reproducible in isolation: generate a 50×44 board row-major with Python `random.Random(0x77b1)` and fill each cell when `random() < 0.38`; input SHA-256 `d5eddbe36538d4209fade63e4c43e710dfe0951976744ff5ffe52ff4a4420f65`. For row 1, expected clue is `[1,1,1,2,1,1,2,1,2,1,2,2,2]`; the process exits 0 but emits a row whose runs are `[1]`. This is a fatal correctness failure. Source inspection locates an unvalidated final fallback: after search attempts fail, it serializes `probGrid(p)` without checking `verifyGrid`.

**Scoring and next step.** The authenticated round endpoint exposes no entries/results, so there is no score gap or top-five comparison available. Before any further submission, validate every final grid immediately before writing; never emit the probability-rounded fallback as a solution, and use remaining work to search or fail closed. Recheck with independent seeds and structured/sparse/dense families to avoid tuning to one generated board. The ledger records two improvement resubmits; the $150 tier now permits up to five total but at most one in a scoring round under current §6. The observed failure should be fixed and independently retested before another attempt.

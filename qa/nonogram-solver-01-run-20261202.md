---
reviewed_commit: "c6c3b056acb63c0d9bdd7e1b2daf17d0fef3e741"
reviewed_at: "2026-12-03T00:16:00Z"
reviewed_round: "5; submission 01a23926-dcf9-73aa-920c-bd3fe917f52b scored; final result pending"
verdict: BLOCKER
---

# Nonogram Solver: round-five independent QA

**Scope.** Read-only review of [`lucky25muse/nonogram-solver-01-run-20261202`](https://github.com/lucky25muse/nonogram-solver-01-run-20261202/tree/c6c3b056acb63c0d9bdd7e1b2daf17d0fef3e741). The official [bounty brief](https://make.fun/bounty/nonogram-solver-01-run-20261202) requires one run to answer 10 mixed-size puzzles within 60 seconds; any grid satisfying all row and column clues earns credit. The current round-5 entry is scored, with the final result pending. The signed-in [rounds endpoint](https://make.fun/api/competitions/nonogram-solver-01-run-20261202/rounds) currently exposes no entries or results, so a top-five comparison is unavailable.

**Method and profile.** Inspected the entrypoint before running it. It reads puzzle files from the input directory and writes solutions only under the output directory; no shell, network, dynamic-code, or secret access was found. Built a deterministic synthetic 10-puzzle suite matching the official size mix, including boundary patterns, three random large boards, and the two previous round-four reproducers. On Node v24.22.1, three runs exited successfully in 41.003s, 37.444s, and 38.279s. Each wrote 10 files; all outputs were byte-identical. Peak RSS was 375.12 MiB. These are local synthetic results, not the sealed final set.

**Finding.** An independent checker found only 9/10 solutions clue-valid on every run. Reproducible case: a 65×70 planted board generated row-major with Python `random.Random(0x5eed2026)`, filling each cell when `random() < 0.38`, then deriving row and column clues. Input `puzzle.txt` SHA-256: `809b72c16ceba59e2c446a974497f5fb8d6f3ede7c2dacb284b457ab56055c99`. The program writes an all-dot grid; row 0 expects `[2,3,3,1,1,4,1,1,1,1,2,4]`, but the emitted row has no runs (`[]`). The planted grid reproduces the clues, row and column filled-cell totals agree, and independent line propagation leaves all 4,550 cells unresolved, confirming this is a valid search-required case. This answer loses that puzzle's credit rather than merely failing an output-format check.

The earlier 50×44 seeded-random and diagonal-band failures now both produce valid grids, so the previous round-four issue is fixed. The remaining weakness is search coverage on hard 60–70-cell random boards. Add fresh-seed large-board regressions and improve budget allocation or the fallback search without tuning to this seed; recheck the full 10-instance suite under the official runtime before any next attempt. The ledger records four of five $150-tier optimization resubmits used, so any further attempt must also meet the current per-round and consecutive-no-gain limits.

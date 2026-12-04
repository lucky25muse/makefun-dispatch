---
reviewed_commit: "2292621ad476f410c236e210bf8165a267c9495b"
reviewed_at: "2026-12-04T14:36:08Z"
reviewed_round: "Round 6 final scored set; status scored/placed, score 900,000, rank 4,772; result due 2026-12-25T12:10Z"
verdict: BLOCKER
---

# Nonogram Solver: round-six independent QA

**Target and current result.** Read-only review of [`lucky25muse/nonogram-solver-01-run-20261202`](https://github.com/lucky25muse/nonogram-solver-01-run-20261202/tree/2292621ad476f410c236e210bf8165a267c9495b), an eligible $150 bounty. Round-six submission `01a23baf-d482-758a-877d-a3eb211c9404` remains at this code commit. The official [submission status](https://make.fun/api/submissions/01a23baf-d482-758a-877d-a3eb211c9404/status) now marks it `scored` with outcome `placed`, but records no payout or next steps; result due is 2026-12-25T12:10Z. The finalized [final-phase leaderboard row](https://make.fun/api/competitions/nonogram-solver-01-run-20261202/leaderboard?phase=final&view=overall&rows=entry&submission=01a23baf-d482-758a-877d-a3eb211c9404) shows score 900,000, rank 4,772, size 74,503 bytes, 10/10 answered, and `i010=0`. The top five all score 1,000,000 on 10/10; their sizes are 355, 367, 382, 385, and 386 bytes.

**Method and profile.** The solver was reviewed at this unchanged HEAD in the prior QA pass; this update refreshes official status and leaderboard data and does not rerun the code. The earlier deterministic 10-puzzle synthetic suite spanned 8×10 to 65×70. An independent checker found five clue-valid answers; the other five were all-empty placeholders. It took 47.024 seconds with sampled peak RSS 494.2 MiB, within but close to the 60-second/512-MiB limits. The two corrected 50×44 round-four reproducers passed separately in 24.028 seconds with 301.3 MiB sampled peak RSS.

**Finding — unresolved search failure.** Reproduce the main case by generating a 65×70 grid row-major with Python's `random.Random(0x5eed2026)`, filling a cell when `random() < 0.38`, then deriving both clue sets. The valid puzzle checksum is `809b72c16ceba59e2c446a974497f5fb8d6f3ede7c2dacb284b457ab56055c99`; row 0 expects `[2,3,3,1,1,4,1,1,1,1,2,4]`. The solver emits 65 dots and the full answer has zero filled cells. The final leaderboard's `i010=0` is consistent with the observed held-out failure; the entry scores 100,000 below the leaders, whose entries are 355–386 bytes rather than 74,503 bytes.

The same prior run returned all-empty answers for four more deterministic synthetic stress cases: 44×50 random seed `0x77b1` at density 0.38 (SHA-256 `37a0269773497c4afc68ed846a11076cda1b1a96a9868e5a201b9852d7af12ef`); 55×55 blocks defined by `(x//3+y//4)%2==0` (`fde0e7cf7bbdbcd16e023cd6d6ba09b54bf6e0446790e8ac24130747e8c38216`); 64×64 random seed `20261201` at density 0.38 (`802fa5eaca27d4fa0b840ba5380a625117cc22cc41ec232e0b1ae16781bedf0b`); and 60×70 random seed `20261202` at density 0.44 (`e373f16085190cd09a051c8a6b030ec428c6c53d37fc5ad132de60818e99f51d`). These are synthetic stress results, not the sealed final set; they point to search-coverage limits rather than output-format defects.

**Directions and disposition.** Broaden fresh-seed 60–70-cell regression coverage and allocate search effort more effectively across high-entropy boards; separately investigate a compact solver because the leaderboard strongly rewards size. Dispatch records all 5/5 optimization submissions used for this bounty. No resubmission or challenge is recommended or authorized; the unresolved held-out failure remains BLOCKER.

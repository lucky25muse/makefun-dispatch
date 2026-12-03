---
reviewed_commit: "edb2d31c4429b7a51a7bda027ca75a1fa4cbf718"
reviewed_at: "2026-12-03T11:08:43Z"
reviewed_round: "Round 4 submission 01a23b2e; at 11:07Z the rounds endpoint showed judged Rounds 1–2 only; no round-3 result or current round-4 score/rank visible"
verdict: HOLD
---

# Apex Serpent GP — read-only QA

Reviewed [`lucky25muse/best-racing-game-20261202-2000`](https://github.com/lucky25muse/best-racing-game-20261202-2000) at current HEAD `edb2d31`; the temporary clone remained clean. The active submission is `01a23b2e-bcf5-76db-8362-edc4ce0c6efe` in round 4 and remains wait-only. At 11:07Z, the official rounds endpoint exposed judged results for Rounds 1–2 only; no round-3 result or current round-4 score/rank was visible. A top-five comparison remains unavailable.

**HEAD refresh and previous finding.** Since the prior review at `5a85b0a`, `createCar` now resolves the class once and derives both its stored ID and stats from that resolved class. This fixes the earlier low-severity mismatch reproduced with `createCar(0, 0, 0, undefined)`, which previously stored `wing` but assigned neutral multipliers. The updated regression assertions cover `undefined`, `null`, and an empty string, requiring both the Wing ID and Wing stats. Other changes add best-lap feedback and result/podium visuals, including seeded confetti. No new blocker or resubmission reason was found in the read-only diff review.

**Verification at `edb2d31`.** `node game/test/steer.test.mjs` and `node game/test/classes.test.mjs` both passed. The latter exercised the new class-normalization cases and full races on both tracks. The prior independent 10-race synthetic matrix (both tracks; seeds 0, 1, 2, 2³¹−1, and 2³²−1; 658 ms, 48.7 MiB peak RSS) was run at `5a85b0a`, not repeated at this HEAD. No fresh render-performance benchmark was run for the new visual effects.

**Disposition.** The earlier class ID/stat mismatch is fixed; no new reproducible issue justifies resubmission. Keep HOLD pending the official result. No contestant-repository or submission changes were made by QA.

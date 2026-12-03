---
reviewed_commit: "edb2d31c4429b7a51a7bda027ca75a1fa4cbf718"
reviewed_at: "2026-12-03T14:23:09Z"
reviewed_round: "Judged Round 3 at 2026-12-03T14:10:11.972Z: submission 01a23b2e ranked #360/6,222 with score 595,499; current Round 5 submission 01a23c44 is wait-only until 2026-12-03T20:00Z"
verdict: HOLD
---

# Apex Serpent GP — read-only QA

Reviewed [`lucky25muse/best-racing-game-20261202-2000`](https://github.com/lucky25muse/best-racing-game-20261202-2000) at HEAD `edb2d31`, matching the reviewed commit. The official [rounds endpoint](https://make.fun/api/competitions/best-racing-game-20261202-2000/rounds) now shows Round 3 judged at 14:10:11.972Z: submission `01a23b2e` ranked #360 of 6,222 with score 595,499. That submission is now superseded; the current Round 5 submission `01a23c44` remains scored and wait-only until 20:00Z. The public [leaderboard](https://make.fun/api/competitions/best-racing-game-20261202-2000/leaderboard?phase=dev&rows=first&limit=5) withholds metrics and returns no rows, so a top-five comparison is unavailable.

**Code review.** Since the previous reviewed commit `5a85b0a`, `createCar` resolves the class once and derives both its stored ID and stats from that resolved class. This fixes the earlier mismatch reproduced with `createCar(0, 0, 0, undefined)`; regression assertions also cover `null` and an empty string. Other changes add best-lap feedback and result/podium visuals, including seeded confetti. The reviewed code has no new reproducible blocker.

**Verification.** At this unchanged HEAD, `node game/test/steer.test.mjs` and `node game/test/classes.test.mjs` passed in the prior review; the latter covers the normalization cases and full races on both tracks. The 10-race synthetic matrix across both tracks and five edge seeds was last run at `5a85b0a`, not repeated because code has not changed. No new render-performance benchmark was run.

**Disposition and directions.** Keep HOLD: the new score does not expose a reproducible defect or justify resubmission, and no contestant code or submission was changed. For any future code iteration, prioritize a fresh held-out multi-seed/two-track check rather than tuning to the dev rank, and measure the added visual effects on low-end rendering hardware.

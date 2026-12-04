---
reviewed_commit: "edb2d31c4429b7a51a7bda027ca75a1fa4cbf718"
reviewed_at: "2026-12-04T10:46:03Z"
reviewed_round: "Round 5 final; submission 01a23c44 finalized 2026-12-03T21:26:15Z: rank #697/1,176, prize rank #696, judge score 468,748 (90% interval 42,006–895,489)"
verdict: HOLD
---

# Apex Serpent GP — read-only QA

Reviewed [`lucky25muse/best-racing-game-20261202-2000`](https://github.com/lucky25muse/best-racing-game-20261202-2000) at HEAD `edb2d31`, matching the reviewed commit. The official [submission status](https://make.fun/api/submissions/01a23c44-0394-770d-b7bf-17ce6cdbd00b/status) now shows Round 5 scored with outcome `placed` and no next action. The [final leaderboard](https://make.fun/api/competitions/best-racing-game-20261202-2000/leaderboard?phase=final&view=overall&rows=entry&submission=01a23c44-0394-770d-b7bf-17ce6cdbd00b) finalized at 2026-12-03T21:26:15.292Z: overall rank #697 of 1,176, prize rank #696, judge score 468,748, and a 90% interval of 42,006–895,489. This replaces the prior report's wait-only status for Round 5. Round 3 had ranked #360 of 6,222 with score 595,499; the rounds and datasets differ, so those scores are not a like-for-like comparison.

**Code review.** Since the previous reviewed commit `5a85b0a`, `createCar` resolves the class once and derives both its stored ID and stats from that resolved class. This fixes the earlier mismatch reproduced with `createCar(0, 0, 0, undefined)`; regression assertions also cover `null` and an empty string. Other changes add best-lap feedback and result/podium visuals, including seeded confetti. The reviewed code has no new reproducible blocker.

**Verification.** At this unchanged HEAD, `node game/test/steer.test.mjs` and `node game/test/classes.test.mjs` passed in the prior review; the latter covers the normalization cases and full races on both tracks. The 10-race synthetic matrix across both tracks and five edge seeds was last run at `5a85b0a`, not repeated because code has not changed. No new render-performance benchmark was run.

**Disposition and directions.** The final result adds no reproducible code defect or basis for a code resubmission, so keep the existing hold. For any future code iteration, prioritize a fresh held-out multi-seed/two-track check rather than tuning to a dev rank, and measure the added visual effects on low-end rendering hardware. No contestant code or submission was changed.

---
reviewed_commit: "3a1426f57d90e4c095f5a834f4b0fb461468a5cd"
reviewed_at: "2026-12-02T21:21:46Z"
reviewed_round: "Round 1; resubmission 01a2389a-956e-762c-b2a6-180e12947014; 0/4 judged, board hidden, no top-five comparison available"
verdict: HOLD
---

# Apex Serpent GP — read-only QA

**Target.** The $100 [`best-racing-game-20261202-2000`](https://make.fun/bounty/best-racing-game-20261202-2000) entry is at [`lucky25muse/best-racing-game-20261202-2000`](https://github.com/lucky25muse/best-racing-game-20261202-2000), commit `3a1426f`. The official [requirements](https://make.fun/api/competitions/best-racing-game-20261202-2000/requirements) call for a playable browser game and game screenshots. QA used a temporary clone; the contestant repo and `ENTERED.md` were not changed.

**Previous steering issue resolved.** In the prior reviewed commit, Left/Right keyboard and mouse steering were reversed. The current input maps left to −1 and right to +1, consistent with the physics convention that positive yaw turns clockwise on screen. The new `game/test/steer.test.mjs` passes all five groups: keyboard, mouse, touch, physics yaw, and end-to-end ArrowLeft. Additional synthetic checks passed 10 mouse-aim cases across five headings, including the ±π wrap, and touch positions at x=0, 319, 320, and 639.

**Gameplay and package checks.** The dossier build and JSON parse succeeded, producing 13 game-tree files and all four screenshots. Headless Chromium 151 rendered the deterministic title, grid, race, and finish scenes at seed 7 with no page exceptions or console errors. A deterministic AI-driven full-field race completed all three laps: all six cars finished after 89.77 simulated seconds. In Node v24.22.1, the steering suite took about 0.09 s (sampled peak RSS 50.5 MiB), the dossier build about 0.20 s (94.4 MiB), and the full race about 0.08 s (62.4 MiB).

**Round status.** The signed-in rounds query shows 0 of 4 rounds judged, no results, and a hidden board. The current submission has not ranked yet, so a top-five comparison is unavailable. No further correctness issue was reproduced. Keep the current entry on hold until official judging; do not resubmit solely on this QA pass. A useful follow-up is to add explicit regressions for pointer cancellation and window-focus loss, alongside the existing ordinary pointer-release coverage, to protect against stuck controls on mobile or tab switches.

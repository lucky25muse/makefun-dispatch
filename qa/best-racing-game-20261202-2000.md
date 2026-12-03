---
reviewed_commit: "8361f1a"
reviewed_at: "2026-12-03T02:23:29Z"
reviewed_round: "Round 1 judged: submission 01a2389a-956e-762c-b2a6-180e12947014 ranked #281/4,221, score 670885; round 2 cutoff 08:00Z"
verdict: HOLD
---

# Apex Serpent GP — read-only QA recheck

**Target.** Public repo [`lucky25muse/best-racing-game-20261202-2000`](https://github.com/lucky25muse/best-racing-game-20261202-2000). Current HEAD `8361f1a` is public but unsubmitted; the counted round-2 entry `01a2389a-956e-762c-b2a6-180e12947014` used `3a1426f`. The scope difference matters: QA did not assess the new commit as a scored submission.

**Tests.** `8361f1a` changes only input handling/tests: blur and visibility reset held controls; `pointercancel` acts as release. `node game/test/steer.test.mjs` passed eight groups (keyboard, mouse, touch signs; physics yaw; ArrowLeft end-to-end; blur, pointer-cancel and visibility resets). Synthetic mixed-pointer and post-reset probes passed; dossier JSON and 13 game files/four screenshots built cleanly. No regression or benchmark hardcoding found. No frame-rate/heap profile or long browser test was run; the changed code is limited to control events.

**Judging.** The [rounds endpoint](https://make.fun/api/competitions/best-racing-game-20261202-2000/rounds) records round 1 of 4 judged at 02:12Z: #281/4,221, judge win-rate score 670,885. Round 2 cutoff is 08:00Z. The earlier entry was superseded. Top-five comparison is unavailable because the rounds response says the board is hidden and the dev leaderboard hides scores.

**Recommendation.** Keep the scored entry on hold. For a future eligible round, exercise the unsubmitted robustness change on real touch devices and test lost-pointer-capture/tab-switch recovery; only then decide whether it merits a new entry under the current per-round cap. This read-only pass did not select, edit or resubmit any entry.

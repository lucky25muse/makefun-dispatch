---
reviewed_commit: "8361f1ad5b908d892b08b996f92d2d86cfb3877c"
reviewed_at: "2026-12-02T22:18:00Z"
reviewed_round: "2; latest submitted entry 01a2389a-956e-762c-b2a6-180e12947014 at 3a1426f; scored, outcome null; current HEAD 8361f1a is unsubmitted"
verdict: HOLD
---

# Apex Serpent GP — read-only QA recheck

**Target.** Public repository [`lucky25muse/best-racing-game-20261202-2000`](https://github.com/lucky25muse/best-racing-game-20261202-2000). The previous review covered commit `3a1426f`; current public HEAD is `8361f1ad5b908d892b08b996f92d2d86cfb3877c`. The latest submitted entry remains `01a2389a-956e-762c-b2a6-180e12947014` at `3a1426f`, round 2, stage scored with no outcome yet. The newer HEAD is public but unsubmitted and is not part of that scored entry. QA used a temporary clone; no contestant or dispatch ledger was changed.

**Change scope.** The new commit changes only `game/src/input.js` and `game/test/steer.test.mjs`. Input handling clears held keyboard, mouse, and touch state on window blur and document visibility changes, and handles `pointercancel` like pointer release. Physics, AI, scoring, screenshots, and dossier logic are unchanged.

**Tests.** `node game/test/steer.test.mjs` passed eight groups: keyboard signs, mouse signs, touch signs, physics yaw, end-to-end ArrowLeft, blur reset, pointer cancellation, and visibility reset. An independent synthetic probe passed mixed-pointer cancellation, visibility reset, and post-reset right-steering checks. The dossier build succeeded with valid JSON, 13 game files, and the four expected screenshots. `git diff --check` was clean.

**Findings.** No input-robustness or prior steering regression was reproduced. Blur and tab-hide release held controls; cancelling one pointer does not clear another active pointer; the prior left/right convention remains correct. The narrow diff showed no benchmark-specific hardcoding or overfit-oriented gameplay change.

**Recommendation and limits.** Keep the current scored submission on hold pending official judging. The robustness commit is technically sound but remains unsubmitted; do not alter or resubmit solely from this QA pass. Reassess after the applicable judging/round state and current quota rules permit it. No gameplay or scoring logic changed in the new commit.

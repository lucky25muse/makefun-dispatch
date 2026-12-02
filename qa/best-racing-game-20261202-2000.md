---
reviewed_commit: "1c0d51c50c115d8660e53c02bd8dba94f3748412"
reviewed_at: "2026-12-02T20:44:20Z"
reviewed_round: "Round 1; entry 01a23878-1554-719d-842f-da781e16f60d; not ranked yet, no top-five board available"
verdict: BLOCKER
---

# Apex Serpent GP — read-only QA

**Target and scope.** The $100 entry for [`best-racing-game-20261202-2000`](https://make.fun/bounty/best-racing-game-20261202-2000) is at the ledger's submitted commit, `1c0d51c`. I used a temporary clone and left the contestant repository and `ENTERED.md` unchanged. The official [requirements](https://make.fun/api/competitions/best-racing-game-20261202-2000/requirements) call for a playable browser game and game screenshots.

**Blocker — left/right steering is reversed (high).** Reproduce on the east-facing start-line straight: dispatch `ArrowLeft` through `createInput`; it returns `steer = +1`. At 200 px/s, one `stepCar` frame (`1/60 s`) changes the heading by `+0.0148 rad`. With screen y increasing downward, that turns right/down, not left/up. `ArrowRight`/D maps to −1 and turns the other way; the mouse-steering formula has the same sign mismatch. See `game/src/input.js` lines 60–74 and `game/src/physics.js` lines 51–56. This makes the core steering controls behave opposite to their labels.

**Checks and limits.** In an offline, read-only-source run on Node v24.22.1, `main.ts` exited successfully; recomputing the vendored `buildDossier` output matched byte-for-byte (399,047 bytes). The package contains 12 game files (65,344 bytes) and four screenshots (247,809 bytes). All four staged `?shot=title|grid|race|finish&seed=7` scenes rendered at 1280×800 with no browser page errors. A deterministic AI-driven three-lap test finished with all six cars in 89.6 simulated seconds. The signed-in rounds query reports 0/3 interim rounds judged and no ranking yet, so no top-five comparison is available.

**Next step.** Correct the sign convention consistently and add regressions for left/right keyboard and mouse steering before any resubmission; then rerun the same full-race and screenshot checks. QA made no entry or resubmission.

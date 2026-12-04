---
reviewed_commit: "544c6719d13abfbfb3fb2e1e90b0b2021a83d5b9"
reviewed_at: "2026-12-04T12:45:39Z"
reviewed_round: "Round 1 of 4; cutoff 2026-12-05T06:00:00Z; official check at 2026-12-04T12:44Z found 0 rounds judged and submission scored, not yet ranked; this account's round-1 slot is used"
verdict: WORTH_RESUBMIT
---

# QA review — `best-space-exploration-game-20261204-1200`

## Scope and official status

Reviewed public repository [`lucky25muse/best-space-exploration-game-20261204-1200`](https://github.com/lucky25muse/best-space-exploration-game-20261204-1200) at commit `544c6719d13abfbfb3fb2e1e90b0b2021a83d5b9`, matching submission `01a24102-0cee-7741-95df-db70cf46831f`. The listed prize is $175, so this entry qualifies for QA under the dispatch threshold.

Fresh read-only checks of the [submission status](https://make.fun/api/submissions/01a24102-0cee-7741-95df-db70cf46831f/status), [blind-round schedule](https://make.fun/api/competitions/best-space-exploration-game-20261204-1200/rounds), and competition status at 2026-12-04T12:44Z report stage `scored`, no outcome or rank yet, and 0 rounds judged. **Round 1 is still in progress until 2026-12-05T06:00:00Z.** This account's round-1 slot is already used (`blind_round_slot.available: false`); the competition itself remains open until 2026-12-07T12:00:00Z. The next step for this submission is to wait for judging. No submission or resubmission was attempted.

## Finding 1 — staged screenshots show an inconsistent mission clock (明显)

**Location:** `game/src/main.js`, `stageShot()`; visual evidence in `screenshots/1-cover.jpg` and `screenshots/3-discover.jpg`.

**Minimal reproduction:** Standard mode starts with 240 seconds. Compare the displayed mission clock with the elapsed time in each staged discovery log:

- Cover: HUD shows `3:24` remaining while the log shows `T+1:36`. At 96 seconds elapsed, expected remaining time is `2:24`; actual is `3:24` (60 seconds too high).
- Discovery: HUD still shows `3:24` while the log shows `T+2:23`. At 143 seconds elapsed, expected is `1:37`; actual is `3:24` (1 minute 47 seconds too high).

`stageShot()` sets `elapsed` to 96 and `timeLeft` to 204 seconds, then advances `elapsed` for later discoveries without updating `timeLeft`. The live `stepGame()` loop does update both fields, so this finding is limited to staged screenshot states rather than evidence of a live-play timer defect.

**Direction:** Derive staged `timeLeft` from the selected mode's duration and `elapsed` (clamped at zero), or advance both through the same deterministic clock routine. Add checks for the 96- and 143-second states and the other staged shots; avoid hard-coded HUD text or values that can fall out of sync.

## Checks and limits

Compared the two staged screenshots and their log timestamps against the 240-second Standard-mode duration, and inspected `stageShot()` and the live timer update. No generated benchmark dataset applies to this deterministic clock-consistency issue; the checked sample was two staged states, and no local judge score was collected (N/A). The entrypoint build `node main.ts` succeeded in a temporary output directory, and the page loaded in an isolated headless browser; this was a build/load smoke check, not a gameplay-performance test.

## Generalization

A fix should keep every staged scene consistent with the authoritative mode duration; patching only these two frames could fail on other shots or if mission duration changes. The contestant repository was not modified, and no submission or resubmission was made.

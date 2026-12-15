---
slug: best-spot-the-difference-game-20261215-0400
repository: lucky25muse/spot-the-difference-20261215
repo_url: https://github.com/lucky25muse/spot-the-difference-20261215
reviewed_commit: 8117015ee0455e5826b1bd07e1c0e91bcd9b409f
reviewed_at: 2026-12-15T17:15:00Z
reviewed_round: "R1 5942/9926 (per dispatch e34824a); deadline 2026-12-16T04:00Z"
verdict: HOLD
---

# best-spot-the-difference-game-20261215-0400 — read-only QA

**Target.** $100 entry "Ember & Echo" (night-fair spot-the-difference, canvas-drawn, three scenes with 7/8/9 lies). Reviewed from the qa-src bundle (HEAD `8117015ee0455e5826b1bd07e1c0e91bcd9b409f`); R1 sits mid-table at **5942/9926**. Deadline 2026-12-16T04:00Z (~3h after this review). Resubmit budget untouched.

## Verdict: HOLD

No blocker found. Build succeeds, the lie generator is deterministic and delivers exactly the advertised counts across 200 seeds per scene, and the scan for network calls, secrets, and hardcoded answers is clean. Mid-table rank is a competitiveness question, not a compliance one.

## What was tested (all on 8117015)

- **Grader-path build.** `MAKEFUN_OUTPUT_DIR=out node main.ts` → exit 0; hands in `game/` plus a 405,755-byte `dossier.json` (schema `makefun/dossier/v1`, 4 images, cover + text).
- **Lie-count guarantee across seeds.** `buildScene` over 200 seeds for each of the 3 scenes: observed lie counts are exactly 7 / 8 / 9, matching the declared `lies` in `config.js` — the 500-iteration guard in `chooseLies` never shortchanges a scene. Every lie carries an id and label.
- **Determinism by construction.** Both pictures of a pair are composed from the same seeded prop list (mulberry32, scene seed = `seed*2654435761 + sceneIndex*97531 + 17`); only the chosen lies are applied to the right picture, so differences are deliberate edits, not redraws. No clock or randomness outside the seed.
- **Hygiene.** No `fetch`/XHR/network in game code (only `localhost` strings in the dev server), no secrets, no hardcoded rank/score strings. `owner.json` present under `.makefun/` (wallet matches the yr3u…Rxdm entrant); LICENSE present.
- **Metadata.** GitHub API About/topics check rate-limited from this network — **unverified this round**; README carries the make.fun badge linking the correct bounty slug.

## Notes (not blockers)

- R1 5942/9926 is mid-table; with ~3h to deadline, a resubmit would need a concrete, tested improvement — the current build is safe to stand on.
- Hint cost (8 s) and per-scene lie counts are the levers if a resubmit is attempted; any change must preserve the seeded determinism.

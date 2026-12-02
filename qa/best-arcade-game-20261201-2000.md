---
reviewed_commit: "e6d687ed6609711f0f0bb15ae9c93d2d2c0fd3a8"
reviewed_at: "2026-12-02T22:18:20Z"
reviewed_round: "4 final; counted submission 01a235d4-b469-7679-82d4-de57cff8daf6; result unranked and finalized"
verdict: BLOCKER
---

# QA review — `best-arcade-game-20261201-2000`

## Scope and status

Reviewed public repository [`lucky25muse/best-arcade-game-20261201-2000`](https://github.com/lucky25muse/best-arcade-game-20261201-2000) at HEAD `e6d687ed6609711f0f0bb15ae9c93d2d2c0fd3a8`, matching the final counted submission. The official [requirements](https://make.fun/api/competitions/best-arcade-game-20261201-2000/requirements) define an offline browser-game deliverable judged through gameplay and screenshots. The account record says the final result was unranked, outside paid places, and the challenge window has ended. No authenticated board or top-five comparison was available; no credentials were used.

## Finding 1 — bulwark shield blocks the wrong direction (明显; core gameplay correctness)

**Location:** `game/src/enemies.js`, `bulwarkBlocks` (approximately lines 140–148).

**Minimal reproduction:** with a bulwark at `(500, 300)` and player at `(400, 300)`, call `bulwarkBlocks(e, world, 100, 0)` for a bullet moving from the player toward the bulwark, then `bulwarkBlocks(e, world, -100, 0)` for a bullet moving away from the bulwark toward the player.

**Expected:** the shield facing the player blocks the incoming shot, but not the shot moving in the opposite direction.

**Actual:** the incoming shot returns `false` and the opposite-direction shot returns `true`. The dot product is checked against the vector from bulwark to player without reversing the incoming bullet direction. This contradicts the README's “frontal shield turns your fire aside — flank them” mechanic.

**Direction:** reverse the incoming-direction test (or use the negative bullet velocity against the player-facing normal) and add front, rear, and diagonal regression cases. This issue affects a named core enemy mechanic. The competition is already finalized, so this is not a request to reopen or resubmit; preserve it as a blocker for any future reuse.

## Finding 2 — staged visual trails use unseeded randomness (轻微; reproducibility)

`game/src/particles.js` uses `Math.random()` in `trail()`, while staged shot scenes reset a seeded world and otherwise advertise repeatable seeded frames. In a two-run 600-step probe, gameplay state reproduced, but moving-player trails can differ between repeated seeded screenshot renders. This affects visual reproducibility, not core game state.

**Direction:** pass the world's seeded RNG into `trail()` or remove randomized trail velocity from staged scenes, then compare repeated `?shot=play|boss|end&seed=N` renders if deterministic imagery is required.

## Checks and limits

Confirmed the public HEAD, clean checkout, submitted commit identity, repository metadata, MIT license, and offline file layout. `node main.ts` completed the dossier build. Deterministic state probes reproduced gameplay state for identical seeds and inputs; the direct `bulwarkBlocks` probe reproduced the shield inversion. Inspected input, player, enemy, world, shot staging, rendering, metadata, and available tests; no repository test suite was present.

No browser was available, so live canvas interaction, pixel comparisons, touch-device behavior, audio, and end-to-end screenshot capture were not tested. The public rounds endpoint did not expose the board without authentication. No contestant or dispatch repository was modified and no submission, challenge, or external action was made.

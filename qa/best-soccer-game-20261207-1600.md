---
slug: best-soccer-game-20261207-1600
repository: lucky25muse/best-soccer-game-20261207-1600
repo_url: https://github.com/lucky25muse/best-soccer-game-20261207-1600
reviewed_commit: 21ae55a655f7a6f68c82c3bfbc6da2969cdacca6
reviewed_at: 2026-12-09T11:46:00Z
reviewed_round: "Final phase: overall rank 17,859, score 308,780; no prize (prize_rank null, prize_eligible false, not_contender); board built 2026-12-09T10:59:37.099Z"
verdict: HOLD
---

# Pitch Rivals (best-soccer-game-20261207-1600) — read-only QA, first review

**Target.** Public $100 entry, submitted 2026-12-07T20:38Z at HEAD `21ae55a655f7a6f68c82c3bfbc6da2969cdacca6`. The final result is now posted: score 308,780, overall rank 17,859, no prize; see the final-result refresh below for the exact board timestamp and rank interpretation.

## Verdict: HOLD

No blocker found. The entrypoint builds cleanly, outputs reproduce byte-identically, all four screenshots match the committed art, and the game renders a complete, coherent match. Compliance items all pass.

## What was tested (all on 21ae55a)

- **Repo hygiene.** MIT LICENSE present; `.makefun/owner.json` present (wallet matches the paired account prefix); topics `game` + `makefun` verified via API; homepage = bounty page verified. Clean clone confirms HEAD.
- **Entrypoint build.** `MAKEFUN_OUTPUT_DIR=… node main.ts` exits 0; produces `game/`, `screenshots/` (4 PNG) and `dossier.json` (419,016 bytes, well under the 4 MiB cap declared in `vendor/makefun-game.ts`).
- **Screenshot fidelity.** All 4 rebuilt screenshots byte-identical to the committed `screenshots/` (`cmp` clean). Visual check: real pitch, two 5-a-side teams, scoreboard MFC 0–0 RVR, match clock, kickoff scene and FULL TIME overlay — a complete game loop, original code-drawn art.
- **Determinism.** Seeded mulberry32 RNG (`game/src/random.js`); two independent full builds produce identical trees (`diff -r` clean).
- **No network.** No fetch/XHR/WebSocket/URL references in `game/src` or `index.html`; no external assets.
- **Hardcode/secret scan.** No API keys, tokens, or suspicious literals across all sources: clean.

## Notes (not blockers)

- **Blind round — do not resubmit.** Dispatch beat marks blind-round grading in progress; resubmit quota 2/2 unused and should stay untouched unless a real defect appears.
- **0–0 in all scenes.** The screenshot scenes show no goals scored; if the blind rubric rewards visible match action, that is an optimization question, not a compliance one.
- **Vendored platform file.** `vendor/makefun-game.ts` (1,203 lines) is the platform dossier builder; no local modifications detected beyond declared caps import.

## Next checkpoint

Final grading is complete; no result checkpoint remains. Re-review only if a new commit or code defect appears.

## Final result refresh (Dec 9 review)

The public HEAD remains `21ae55a655f7a6f68c82c3bfbc6da2969cdacca6`, matching the reviewed commit; existing build, determinism, screenshot, and hygiene findings remain applicable. The official final row, built `2026-12-09T10:59:37.099Z`, has score **308,780**, overall rank **17,859**, `prize_rank: null`, `prize_eligible: false`, and `not_contender: true`; submission status is scored/unranked with no next step. The board's `placed: 4696` is not a field-size denominator, so the rank is intentionally not written as `#17,859/4,696`. No prize is indicated. [Exact final leaderboard row](https://make.fun/api/competitions/best-soccer-game-20261207-1600/leaderboard?phase=final&view=overall&rows=entry&submission=01a2523b-1fa2-7581-9b85-a4d9656cd024) · [Submission status](https://make.fun/api/submissions/01a2523b-1fa2-7581-9b85-a4d9656cd024/status).

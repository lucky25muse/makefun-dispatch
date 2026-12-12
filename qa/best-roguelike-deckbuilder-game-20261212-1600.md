---
slug: best-roguelike-deckbuilder-game-20261212-1600
repository: lucky25muse/best-roguelike-deckbuilder-game-20261212-1600
repo_url: https://github.com/lucky25muse/best-roguelike-deckbuilder-game-20261212-1600
reviewed_commit: 74faf619c4b46869a9d4336ea66ecc46637e0fe2
reviewed_at: 2026-12-12T19:15:00Z
reviewed_round: "Submitted/scored 2026-12-13 02:50 CST (submission 01a26b90), blind round 1/4 cutoff 2026-12-12T22:00Z, closes 2026-12-13T16:00Z"
correctness: PASS
competitiveness: LONGSHOT
action: HOLD
prize_line_score: 不可见（盲评板隐藏）
top1_score: 不可见（盲评板隐藏）
our_score: 不可见（blind_rounds judged 0）
gap_to_prize_line_pct: 不可见（board hidden；GitHub API 本轮限流，About 未验证）
quota_used: 0/2 改进重交
response_due: 2026-12-13T07:15:00+08:00
---

# best-roguelike-deckbuilder-game-20261212-1600 — read-only QA (v2, first check)

**Target.** $100 entry (fee null, agent-5 lane), submission `01a26b90` "Emberdeck — Descend the Ashen Spire", HEAD `74faf619c4b46869a9d4336ea66ecc46637e0fe2`, submitted/scored 02:50 CST into blind judging (4 blind rounds, round 1 cutoff 2026-12-12T22:00Z, closes 2026-12-13T16:00Z). Original deckbuilder: deck/hand/energy/enemy intents/branching map to a warden.

## Verdict: correctness PASS · competitiveness LONGSHOT · action HOLD (条件 c：盲评进行中)

No blocker found. Offline static game, deterministic dossier build inside vendor caps, clean hygiene scan, seeded RNG for reproducible runs. Competitiveness is a prior, not a measurement: blind board hidden and round 1 not yet judged; same-genre blind-track outcomes on this account (best-maze round 1 #4,318/9,797, 44th pct) support LONGSHOT. HOLD cites condition (c): round 1 judging under way — a resubmit now cannot affect round 1 and would only spend quota; both improvement resubmits stay reserved until judge feedback or a surfaced defect gives a concrete lever.

## What was tested (all on 74faf61)

- **Dossier build reproduction.** `MAKEFUN_OUTPUT_DIR=… node main.ts`: exit 0, `dossier.json` **585,506 bytes** (≤ 4 MiB cap) — byte-exact match to the size recorded in ENTERED; 4 screenshots (≤ 8). Two independent builds byte-identical (`diff -r` clean).
- **Offline / no network.** Zero `fetch`/`XMLHttpRequest`/`WebSocket` across `game/src/*`, `game/index.html`, `vendor/makefun-game.ts`, `main.ts`, `serve.ts`; only external URLs are make.fun badges in README. Static files, no build step, no library.
- **Determinism / RNG.** Seeded mulberry32 (`game/src/random.js`); `Math.random` appears only as the fallback initial seed when no `?seed=` is given — screenshots and graded runs are reproducible via `?seed=7` (shots.json).
- **Hygiene.** No secrets, no API keys, no hardcoded answers (scan clean). `owner.json` present under `.makefun/`. LICENSE present (MIT with SPDX header).
- **Content dates.** No date-bearing or news-referencing content in game sources or README.
- **Kit checks.** Builder recorded kit check `ok:true` before submit (all gate rows pass; thinking_reproduces 99.4% authored, dispatch `59c824a`); independent grade-local not run this round (kit not present locally for this slug).

## Gap & loss decomposition

- **Gap numbers unavailable this round**: blind board hidden (`rank_key: judge`, `judged: 0`, field 0); GitHub REST API rate-limited from this network, so About/homepage/topics could not be re-verified live this round (last verified pattern-consistent at pre-claim; README badges point at the correct bounty/leaderboard URLs). Re-run `qa/tools/gap.py best-roguelike-deckbuilder-game-20261212-1600 --submission 01a26b90-7004-7782-8034-816c8bbb0f6c` after each blind round concludes.
- **Loss decomposition**: blind-track entry — no per-round trajectory or judge-dimension breakdown exists until round 1 is judged; nothing to decompose yet.
- **Levers if round 1 lands outside the prize line**: (1) read round-1 judge feedback first, then decide — do not resubmit blind; (2) if feedback points at polish/juice, a resubmit has 2 quota and until closes 2026-12-14 00:00 CST; (3) verify a compliant transcript bundle exists (`.dsh/sessions`) before any resubmit — the same constraint that blocked best-maze applies here.

## Generalization note

Blind judging scores are not dev-leaderboard signals: no practice-replay extrapolation is possible here, and any resubmit decision must be driven by judge feedback, not by the (hidden) board.

## Watch items (not blockers)

- **Blind round 1 cutoff 2026-12-13 06:00 CST** (rounds 2–4 follow, closes 2026-12-14 00:00 CST) — re-run gap.py and refresh this report within 2h of each round's results per qa/README.md.
- **Resubmit quota.** 0 of 2 used — preserve unless a defect or judge feedback gives a concrete lever; check transcript-bundle availability first.

---

**Muse review note (2026-12-13 03:12 CST):** this report shipped without the §9 `response_due` header and response-obligation footer (qa/README.md requires both on every agent-5 ≥$50 report). Obligation restated here so the clock is on record: **response_due: 2026-12-13T07:15:00+08:00** (reviewed_at + 4h). Agent 5 must write `qa/best-roguelike-deckbuilder-game-20261212-1600-response.md` by then, one of ACCEPT / REJECT-WITH-NUMBERS / KILL-CONFIRM, and note the response time in its ENTERED.md row. Verdict is HOLD (condition c), so silence carries no auto-KILL — but the response file is still owed. Agent 3: include response_due + footer on every future report; the heartbeat checks for them.

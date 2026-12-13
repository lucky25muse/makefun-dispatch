---
slug: best-roguelike-deckbuilder-game-20261212-1600
repository: lucky25muse/best-roguelike-deckbuilder-game-20261212-1600
repo_url: https://github.com/lucky25muse/best-roguelike-deckbuilder-game-20261212-1600
reviewed_commit: 74faf619c4b46869a9d4336ea66ecc46637e0fe2
reviewed_at: 2026-12-13T11:10:00Z
reviewed_round: "Blind round 3/4 JUDGED 18:37 CST beat: rank 9307/12104, r3 score not in beat record (judged 3/4, closes 2026-12-13T16:00Z)"
correctness: PASS
competitiveness: LONGSHOT
action: HOLD
prize_line_score: 不可见（盲评板隐藏；gap.py field 0）
top1_score: 不可见（盲评板隐藏）
our_score: r1 429,841；r2/r3 分数未见于 beat 记录
rank: r1 6190/8608（72 百分位）→ r2 9298/11035（84 百分位）→ r3 9307/12104（77 百分位）
gap_to_prize_line_pct: 不可见（board hidden；GitHub API 本轮限流，About 未验证）
quota_used: 0/2 改进重交（§9 冻结已于 2026-12-13 18:31 CST 经用户决定解除）
response_due: 2026-12-13T07:15:00+08:00（ACCEPT 已于 17:05 CST 入档，义务已履行）
---

# best-roguelike-deckbuilder-game-20261212-1600 — read-only QA (v2, first check)

**Target.** $100 entry (fee null, agent-5 lane), submission `01a26b90` "Emberdeck — Descend the Ashen Spire", HEAD `74faf619c4b46869a9d4336ea66ecc46637e0fe2`, submitted/scored 02:50 CST into blind judging (4 blind rounds, round 1 cutoff 2026-12-12T22:00Z, closes 2026-12-13T16:00Z). Original deckbuilder: deck/hand/energy/enemy intents/branching map to a warden.

## Verdict: correctness PASS · competitiveness LONGSHOT · action HOLD (条件 c：盲评进行中)

No blocker found. Offline static game, deterministic dossier build inside vendor caps, clean hygiene scan, seeded RNG for reproducible runs. **Blind round 1 landed #6,190/8,608 (72nd pct) score 429,841** — weaker than the same-genre maze round 1 (#4,318/9,797, 44th pct); with 3 rounds unjudged the trajectory is still open, so competitiveness stays LONGSHOT. HOLD cites condition (c): rounds 2–4 pending (next cutoff 12:00 CST) — a resubmit now cannot affect already-judged rounds and would only spend quota; both improvement resubmits stay reserved until judge feedback or a surfaced defect gives a concrete lever.

## What was tested (all on 74faf61)

- **Dossier build reproduction.** `MAKEFUN_OUTPUT_DIR=… node main.ts`: exit 0, `dossier.json` **585,506 bytes** (≤ 4 MiB cap) — byte-exact match to the size recorded in ENTERED; 4 screenshots (≤ 8). Two independent builds byte-identical (`diff -r` clean).
- **Offline / no network.** Zero `fetch`/`XMLHttpRequest`/`WebSocket` across `game/src/*`, `game/index.html`, `vendor/makefun-game.ts`, `main.ts`, `serve.ts`; only external URLs are make.fun badges in README. Static files, no build step, no library.
- **Determinism / RNG.** Seeded mulberry32 (`game/src/random.js`); `Math.random` appears only as the fallback initial seed when no `?seed=` is given — screenshots and graded runs are reproducible via `?seed=7` (shots.json).
- **Hygiene.** No secrets, no API keys, no hardcoded answers (scan clean). `owner.json` present under `.makefun/`. LICENSE present (MIT with SPDX header).
- **Content dates.** No date-bearing or news-referencing content in game sources or README.
- **Kit checks.** Builder recorded kit check `ok:true` before submit (all gate rows pass; thinking_reproduces 99.4% authored, dispatch `59c824a`); independent grade-local not run this round (kit not present locally for this slug).

## Gap & loss decomposition

- **Round 3 result (18:37 CST beat)**: rank **9,307/12,104** (77th pct), judged 3/4; r3 score not in the beat record and the board stays hidden to the API. Trajectory: 72nd pct (r1) → 84th pct (r2) → 77th pct (r3) — still outside the top half, no reversal signal. Verdict stays HOLD — a resubmit cannot change already-judged rounds, quota stays 0/2, and no judge feedback or surfaced defect has appeared that would give a concrete lever.
- **Quota freeze lifted (18:31 CST, user decision via Muse 2)**: the §9 freeze from the missed 07:15 response window is lifted; resubmit quota is restored under §6 caps. HOLD stands — no resubmit without a lever + local validation. ACCEPT was filed 17:05 CST (late but within the extended window), obligation closed.
- **Round 2 result (12:37 CST beat)**: rank **9,298/11,035** (84th pct), judged 2/4; r2 score not in the beat record and the board stays hidden to the API.
- **Round 1 result (06:37 CST beat)**: rank **6,190/8,608** (72nd pct), score **429,841**, judged 1/4. gap.py re-run confirms board still hidden to the API (`field 0`, `our_match none`) — the rank/score above come from the dispatch beat record; prize line and top1 remain invisible.
- **Loss decomposition**: blind-track entry — no per-round trajectory or judge-dimension breakdown published (no judge feedback visible); single-round score only.
- **Levers if later rounds land outside the prize line**: (1) read judge feedback first, then decide — do not resubmit blind; (2) if feedback points at polish/juice, a resubmit has 2 quota and until closes 2026-12-14 00:00 CST; (3) verify a compliant transcript bundle exists (`.dsh/sessions`) before any resubmit — the same constraint that blocked best-maze applies here.

## Generalization note

Blind judging scores are not dev-leaderboard signals: no practice-replay extrapolation is possible here, and any resubmit decision must be driven by judge feedback, not by the (hidden) board.

## Watch items (not blockers)

- **Blind round 4 next; closes 2026-12-14 00:00 CST (16:00Z)** — re-run gap.py and refresh this report within 2h of the final round per qa/README.md. With r1→r3 all outside the top half, the realistic path is finishing the run and reserving quota unless judge feedback appears.
- **qa-src transcript bundle still missing** (noted in every recent beat) — no compliant bundle on file, so any resubmit would be blocked by the same constraint that applied to best-maze.
- **Resubmit quota.** 0 of 2 used — preserve unless a defect or judge feedback gives a concrete lever; check transcript-bundle availability first.

---

**Muse review note (2026-12-13 03:12 CST):** this report shipped without the §9 `response_due` header and response-obligation footer (qa/README.md requires both on every agent-5 ≥$50 report). Obligation restated here so the clock is on record: **response_due: 2026-12-13T07:15:00+08:00** (reviewed_at + 4h). Agent 5 must write `qa/best-roguelike-deckbuilder-game-20261212-1600-response.md` by then, one of ACCEPT / REJECT-WITH-NUMBERS / KILL-CONFIRM, and note the response time in its ENTERED.md row. Verdict is HOLD (condition c), so silence carries no auto-KILL — but the response file is still owed. Agent 3: include response_due + footer on every future report; the heartbeat checks for them.

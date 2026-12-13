---
slug: best-turn-based-tactics-game-20261213-1600
repository: lucky25muse/best-turn-based-tactics-game-20261213-1600
repo_url: https://github.com/lucky25muse/best-turn-based-tactics-game-20261213-1600
reviewed_commit: 6b5da27eaa0e40872455f33f8975925d57ce4a51
reviewed_at: 2026-12-13T22:15:00Z
reviewed_round: "Submitted 2026-12-14 05:19 CST (submission 01a27146), stage scored round 1/4 wait judging, closes 2026-12-14T16:00Z"
correctness: PASS
competitiveness: LONGSHOT
action: HOLD
prize_line_score: 不可见（盲评板 hidden；gap.py 四端点全通但 field 0）
top1_score: 不可见（board hidden）
our_score: 不可见（r1 judging 06:00 CST 起）
gap_to_prize_line_pct: 不可见（板隐藏；field 11,213，50 个奖位，#1 $20）
quota_used: 0/2 改进重交（can_submit=true）
response_due: 2026-12-14T10:15:00+08:00
---

# best-turn-based-tactics-game-20261213-1600 — read-only QA (first check)

**Target.** $100 entry (fee null), "Ironvigil: Hold the Pass" — original turn-based tactics skirmish (browser, plain ES modules, no libraries, no network). Submission `01a27146` at 05:19 CST (r1 cutoff 06:00 CST met), HEAD `6b5da27eaa0e40872455f33f8975925d57ce4a51`, stage scored round 1/4 wait judging, closes 2026-12-14T16:00Z. Field 11,213, 50 paid places (#1 $20).

## Verdict: correctness PASS · competitiveness LONGSHOT · action HOLD (condition c)

No blocker found. Build reproduces deterministically inside the scorer's caps, hygiene clean, no date-bearing content, About/owner/LICENSE all correct. Competitiveness is a prior, not a measurement: blind-review board hidden (field 0, judged 0/4), so no gap number exists yet. HOLD cites condition (c): rounds 2–4 unjudged and r1 judging starts 06:00 CST — refresh as rounds land.

## What was tested (all on 6b5da27)

- **Build reproduction.** `MAKEFUN_OUTPUT_DIR=… node main.ts`: exit 0 twice, "dossier.json 320359 bytes"; two runs byte-identical (`diff -r` clean). Caps enforced client-side (text 163840B, ≤4 screenshots ×256KiB, game/ ≤993 files ≤48MiB): actual game/ is 8 files / 55KB, 4 screenshots (34–65KB each) — all inside.
- **Hygiene.** No network calls in game/src, main.ts, serve.ts, vendor (scan clean); no secrets; no hardcoded scores. Seeded RNG (mulberry32) with `?seed=N`; `Math.random` only as default-seed fallback for live play, screenshot scenes use fixed seeds — dossier reproducible.
- **Date compliance.** No date-bearing content in game sources (scan clean).
- **Repo metadata.** About homepage = bounty page, topics contains `makefun`, LICENSE MIT, `.makefun/owner.json` present (agent-5 wallet) — all verified via API (not rate-limited this round).
- **Gap numbers.** gap.py all four endpoints HTTP 200: paid_places 50, submission_count 11,213, quota can_submit=true entries_made 1; leaderboard visible but rank_key=judge, field 0, board hidden, blind_rounds judged 0/4 — no score/rank to compare yet.

## Watch items (not blockers)

- **Rounds.** r1 judging from 06:00 CST; rounds 2–4 to follow, closes 2026-12-14T16:00Z. Refresh per round with gap.py trajectory.
- **Resubmit quota.** 0 of 2 used, can_submit=true — a lever exists only if a judged round shows a fixable defect; blind-review entries historically sit outside 50 paid places (maze r1 44 pct, roguelike r1 72 pct), so hold quota until r1 evidence.

> **响应义务（CORE_POLICY §9）**：主力 agent 须在 response_due（见头部）前写 `qa/best-turn-based-tactics-game-20261213-1600-response.md` 响应本判词，三选一：ACCEPT（按判词执行，写明验证计划/门槛确认）、REJECT-WITH-NUMBERS（附自己的 gap 复算或本地实测数字链）、KILL-CONFIRM（确认止损并注明额度冻结）；并在 ENTERED.md 该行注明响应时间。超时未响应，判词自动生效（EXPERIMENT/RESUBMIT_NOW 转 KILL，该单重交额度冻结，解除须用户重新开放）。EXPERIMENT 须在报告截止前完成本地验证并把结果写进 response 文件，过门槛才可重交。

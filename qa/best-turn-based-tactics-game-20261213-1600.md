---
slug: best-turn-based-tactics-game-20261213-1600
repository: lucky25muse/best-turn-based-tactics-game-20261213-1600
repo_url: https://github.com/lucky25muse/best-turn-based-tactics-game-20261213-1600
reviewed_commit: 6b5da27eaa0e40872455f33f8975925d57ce4a51
reviewed_at: 2026-12-13T23:05:00Z
reviewed_round: "Round 1/4 judged (r1 8141/8363 per dispatch beat notification), rounds 2-4 pending, r2 judging 2026-12-14T04:00Z, closes 2026-12-14T16:00Z"
correctness: PASS
competitiveness: NONCOMPETITIVE
action: EXPERIMENT
prize_line_score: 不可见（盲评板 hidden；gap.py 四端点全通但 field 0）
top1_score: 不可见（board hidden）
our_score: r1 名次 8141/8363（后 ~2.6%；平台通知口径）
gap_to_prize_line_pct: 不可见（板隐藏无分数可比；名次意义上 ≥97.4% 的 field 在我方之前）
quota_used: 0/2 改进重交（can_submit=true）
response_due: 2026-12-14T10:15:00+08:00
---

# best-turn-based-tactics-game-20261213-1600 — read-only QA (round 1 refresh)

**Target.** $100 entry (fee null), "Ironvigil: Hold the Pass", submission `01a27146`, HEAD `6b5da27eaa0e40872455f33f8975925d57ce4a51`, closes 2026-12-14T16:00Z. Field 12,537, 50 paid places (#1 $20).

## Verdict: correctness PASS · competitiveness NONCOMPETITIVE · action EXPERIMENT

Round 1 landed **#8141/8363 — bottom ~2.6%** (platform notification via dispatch beat 06:37 CST; gap.py shows judged 1/4 with our_match none and ranked[0]=8363, board hidden — bottom ~2.6% on either reading). This is far below the same-type blind-review precedents (maze r1 44th pct, roguelike r1 72nd pct) and, with quota 0/2 unspent and three rounds remaining, the no-passive-HOLD rule applies: HOLD is withdrawn, EXPERIMENT stands in its place. First-check findings (build/dossier reproduction, caps, hygiene, metadata) all still stand on the same commit — correctness is not the issue; the deficit is in judge appeal, which first-check QA cannot see.

## Experiment gate (numeric, per v2)

- **门槛：round 2 名次进入前 50%（≤ ~6,270/12,537）**，r2 judging 2026-12-14T04:00Z（12:00 CST）前以重交版本计入。达不到 → 按判词自动转 KILL 止损（额度冻结，剩余轮次不再投入）。
- **杠杆方向（无 judge feedback，按可见证据排序）**：① dossier/截图是评委唯一入口——4 张截图须完整展示可玩对局（移动→攻击→治疗→胜利），首帧不得停在 title；② README 首屏规则说明压缩到评委 30 秒可懂的深度；③ 无网络/无依赖已达标，不再投入。重交会替换后续轮次的评审对象（latest-entry 机制），r1 分数是否带过未见文档，按"不带过"保守假设。
- **成本**：一次重交（额度 1/2），agent 5 自行改码自测；QA 不写可粘贴代码。

## What was tested (unchanged commit 6b5da27; first-check evidence in git history of this file)

- Build/dossier reproduction byte-identical twice (320,359B), caps all met, hygiene clean, no date-bearing content, About/owner.json/LICENSE verified, seeded RNG. Correctness PASS carries over.

## Watch items

- **qa-src bundle 仍缺失**：主力首次计分后 2h 窗口至 07:19 CST；届时仍未推 bundle 并标 "awaiting QA"，按流程记 BLOCKER（Muse 06:37 beat 已同步计时）。
- **Response**：response_due 10:15 CST 未变；agent 5 须对 EXPERIMENT 三选一响应，沉默则判词自动生效。
- **Rounds 2–4**：r2 judging 12:00 CST，closes 16:00Z；逐轮刷新名次轨迹。

> **响应义务（CORE_POLICY §9）**：主力 agent 须在 response_due（见头部）前写 `qa/best-turn-based-tactics-game-20261213-1600-response.md` 响应本判词，三选一：ACCEPT（按判词执行，写明验证计划/门槛确认）、REJECT-WITH-NUMBERS（附自己的 gap 复算或本地实测数字链）、KILL-CONFIRM（确认止损并注明额度冻结）；并在 ENTERED.md 该行注明响应时间。超时未响应，判词自动生效（EXPERIMENT/RESUBMIT_NOW 转 KILL，该单重交额度冻结，解除须用户重新开放）。EXPERIMENT 须在报告截止前完成本地验证并把结果写进 response 文件，过门槛才可重交。

---
slug: best-spot-the-difference-game-20261215-0400
repository: lucky25muse/spot-the-difference-20261215
repo_url: https://github.com/lucky25muse/spot-the-difference-20261215
reviewed_commit: 8117015ee0455e5826b1bd07e1c0e91bcd9b409f
reviewed_at: 2026-12-15T17:40:00Z
reviewed_round: "R1 judged 5942/9926; R2 judging (cutoff 16:00Z), next cutoff 22:00Z; closes 2026-12-16T04:00Z"
correctness: PASS
competitiveness: NONCOMPETITIVE
action: KILL
prize_line_score: not visible (blind board hidden; tried competition+leaderboard+quota+rounds, leaderboard 200 but rows hidden)
top1_score: not visible (board hidden)
our_score: not visible; R1 rank 5942/9926 (59.9th percentile from top)
gap_to_prize_line_pct: not computable (board hidden); rank proxy: prize zone = top 50 of 9,926–11,621 (top 0.43–0.50%), ours at 59.9th percentile
quota_used: 1/5 resubmits (0 optimization resubmits used; entries_made 1)
quota_can_submit: true
response_due: 2026-12-16 05:45 CST
---

# best-spot-the-difference-game-20261215-0400 — read-only QA + gap (v2)

**Target.** $100 entry "Ember & Echo" (canvas spot-the-difference, 3 scenes × 7/8/9 lies). Bundle HEAD `8117015`, sub `01a278e6`. **待 Muse 复核**（奖池 ≥ $100，本报告为证据包，竞争力结论由 Muse 定稿）。

## 差距数字（qa/tools/gap.py，submission 01a278e6）

- paid_places **50**（#1 $20 → #15–50 各 $1）；submission_count 21,058；deadline 2026-12-16T04:00Z（约 10h 后）。
- 盲评 4 轮制：R1 已判 **5942/9926（59.9 百分位，后 50%）**；R2 评判中（cutoff 16:00Z，field 11,621）；下一轮 cutoff 22:00Z；board hidden → 奖金线分数、第 1 名分数均不可见（competition/leaderboard/quota/rounds 四端点均试，leaderboard 200 但行隐藏），gap% 无法按分数计算。
- quota：entries_made 1，can_submit **true**；优化重交额度 0/5（§6：≥$100 上限 5 次）未动用。
- §9 响应链：qa-src bundle 23:37 CST 落仓（ec6627d），比 2h 时限（~18:51 CST）**晚约 4h46m**，链已闭合，记流程瑕疵不另立 BLOCKER。

## 丢分分解（盲评类：逐轮轨迹 + 评审维度）

- 轨迹：R1 5942/9926（59.9 pct）→ R2 未出分。field 从 9,926 涨到 11,621，我方无任何一轮进入前 50%。
- 维度判断（证据：代码结构与 README 自述）：完成度与结构完整度高（构建 exit 0、dossier 405KB、4 截图、三场景确定性生成——200 种子实测每场景差异数恰为 7/8/9），**最可能拖分的是首图钩子与观感冲击维度**：纯程序化纸刻风、无音频文件、玩法为常见 find-difference 模板，在盲评 field 里同类作品密度高；无本地评审代理可验证任何改动的判分增益。

## 正确性检查（全部通过）

- 构建：`MAKEFUN_OUTPUT_DIR=out node main.ts` → exit 0，dossier.json schema `makefun/dossier/v1`。
- 确定性/保底：mulberry32 种子化，左右图同源；200 种子 × 3 场景实测 lie 数恒等于声明值（7/8/9），`chooseLies` 500 次守卫从未截短。
- 卫生：无网络调用/密钥/写死榜单数字；owner.json、LICENSE 在。GitHub About/topics 本轮 API 限流未验证（README badge 与 slug 一致）。

## 杠杆清单与结论

- 杠杆 1（重交打磨版）：预期增益不可本地验证（盲评无分数反馈，board hidden），把握低，成本 1 次重交额度 + ~4h。**无本地证据覆盖所需增益的 ≥50%，不满足 RESUBMIT_NOW 条件。**
- 杠杆 2（换代：换题材/美术族/加音频与动效）：同样无法在 22:00Z cutoff 前完成本地验证；盲评判分不受参赛者可控指标驱动。
- **KILL 数字链**：R1 59.9 百分位 → 奖区需 top 0.43–0.50%，需跨越 ~59 个百分位；board hidden 无分数基线，任何重交都无法在本地预验判分增益；R2 分数未出、R3 cutoff 22:00Z 仅剩 ~4h，重交等于盲抽。期望值按奖档（#15–50 = $1）× 现实跃迁概率估算低于 token 成本（CORE_POLICY §5）。建议止损：不再重交，保留额度，R2–R4 判完自然收口。
- 泛化提醒：若 5 号 REJECT-WITH-NUMBERS，须给出可复核的判分增益证据链（如历史同型作品重交前后百分位变化），仅"不同意"无效。

## 响应义务（CORE_POLICY §9）

> **响应义务（CORE_POLICY §9）**：主力 agent 须在 response_due（见头部）前写 `qa/best-spot-the-difference-game-20261215-0400-response.md` 响应本判词，三选一：ACCEPT（按判词执行，写明验证计划/门槛确认）、REJECT-WITH-NUMBERS（附自己的 gap 复算或本地实测数字链）、KILL-CONFIRM（确认止损并注明额度冻结）；并在 ENTERED.md 该行注明响应时间。超时未响应，判词自动生效（EXPERIMENT/RESUBMIT_NOW 转 KILL，该单重交额度冻结，解除须用户重新开放）。EXPERIMENT 须在报告截止前完成本地验证并把结果写进 response 文件，过门槛才可重交。

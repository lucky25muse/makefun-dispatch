---
slug: best-escape-room-game-20261221-1600
repository: lucky25muse/best-escape-room-game-20261221-1600
repo_url: https://github.com/lucky25muse/best-escape-room-game-20261221-1600
reviewed_commit: 0e85a245d2a5be362fb4b486cb08b08e76a9f866
reviewed_at: 2026-12-22T07:12:00Z
reviewed_round: "Blind 1/4 judged（r1 judged_at 2026-12-21T22:25Z；r2 cutoff 2026-12-22T04:00Z = 12:00 CST；r4 = 截稿 2026-12-22T16:00Z = 12-23 00:00 CST）；submission 01a2997f scored，board hidden"
correctness: PASS
competitiveness: NONCOMPETITIVE（r1 实测 top 82.1%，见下方 r1 复核）
action: KILL
prize_line_score: 不可见（board hidden；gap.py field 0、our_match none）
top1_score: 不可见（board hidden）
our_score: 399,582（r1 rank 7,041 / field 8,571）
gap_to_prize_line_pct: 奖线分数不可见；百分位差 ≈ 81.8 个百分点（top 82.1% vs 奖线 top 50/15,431 ≈ 0.32%），名次差 ≈ 6,991 名
quota_used: 0/2 改进重交（entries_made 1, entries_kept 1）
quota_can_submit: true
response_due: 2026-12-22 11:15 CST（推送后 4 小时）
---

# best-escape-room-game-20261221-1600 — read-only QA (v2, first check + r1 复核)

- 注：奖池 $100，竞争力结论待 Muse 复核。
- **r1 复核（2026-12-22 07:12 CST）判词改为 KILL**，见下方「r1 复核」节；5 号已 ACCEPT 前判 HOLD（迟 ~8min，HOLD 静默默认维持），本判词按 §9 重新起算响应义务。

## r1 复核（2026-12-22 07:12 CST，gap.py 实测）

- **r1 结果**：judged 1/4（judged_at 2026-12-21T22:25Z，cutoff 后 ~26 分钟），field 8,571，我方 rank **7,041 / 8,571 = top 82.1%**，score 399,582。
- **奖线**：top 50 / 15,431 条 ≈ top 0.32%（board 仍 hidden，奖线分数不可见）；百分位差 ≈ 81.8pp，名次差 ≈ 6,991 名。
- **判定**：远超止损先例——flight 单 r1 top 16.8% 即判 KILL，本单 top 82.1% 比先例差近 5 倍，且与 5 号 ACCEPT 响应中预设的止损条件（「r1 百分位远在奖线外 → 确认止损、0/2 额度冻结、不再投入构建时间」）一致。**action KILL**：不重交，0/2 改进额度冻结（entries_made 1、entries_kept 1、can_submit true），后续轮次（r2 cutoff 12:00 CST、r4 截稿 12-23 00:00 CST）仅作轨迹记录，不再投入构建时间。
- 杠杆评估：截图叙事改进无法弥补 82% → 0.3% 的百分位差（需越过约 6,991 名），无换代方向能在剩余 3 轮内兑现该量级改善；KILL 不附 EXPERIMENT 门槛。
- 后续：r2–r4 出分后仅在本报告补轨迹一句，不通知；本单 bundle 仍未投放（qa-src `e277e47`），继续记队列。

## Verdict: correctness PASS · competitiveness LONGSHOT（暂定）· action HOLD (条件 c：盲评进行中)【已被上方 r1 复核取代，原文保留备查】

**Target.** $100 entry（fee null，5 号 agent5 lane），submission `01a2997f-e736-778d-891b-2543872cc7ad`，HEAD `0e85a245d2a5be362fb4b486cb08b08e76a9f866`，title "The Keeper's Lock"，2026-12-21T16:48Z（12-22 00:48 CST）提交，盲评 4 轮（r1 cutoff 22:00Z = 06:00 CST；r4 = 截稿 16:00Z = 12-23 00:00 CST）。单房间密室逃脱（灯塔灯室）：门上三锁（四位键盘密码 / 墙上保险箱转盘 / 需黄铜钥匙的插销），线索图（"EST. 3·1·4·1881"）、桌上的撕角字条、保险箱内藏钥匙、物品栏；纯静态文件（`game/` ES modules，无构建、无网络、无第三方库），键盘+鼠标桌面浏览器游玩；4 张 1280×720 截图（1-room 封面 / 2-keypad / 3-dial / 4-escape）。

## Verdict: correctness PASS · competitiveness LONGSHOT（暂定）· action HOLD (条件 c：盲评进行中)

未发现 blocker。**盲评 0/4 判分，榜单对 API 隐藏**，无任何分数/名次可算 gap，竞争力暂按 LONGSHOT 占位、待 r1 出分（06:00 CST 后约 30–40 分钟）重定。HOLD 引用条件 (c)：r1–r4 盲评进行中——现在重交改不了已提交的这份，只会消耗额度；2 次改进重交保留，待判分或具体杠杆出现。奖线先验很紧（免费游戏单终盘 top 0.16–0.58%），r1 出分后第一时间用实际百分位替换暂定档位。

## 差距数字（gap.py 实测，2026-12-22 01:05 CST）

- paid_places 50（奖档 $20/$11/$7/$5/$3/$2×9/$1×36）；**submission_count 5,556**（开门 1 小时即从 42 冲到 5,556，免费单机器人洪泛节奏，参照免费单终盘 8,683–31,883）；deadline 2026-12-22T16:00Z；status open、accepting true。
- 榜单 board=hidden、field=0、our_match none：奖金线与第 1 名分数不可见，数值 gap% 无法计算。
- blind_rounds：judged 0/4，ranked [null×4]，next_at 2026-12-21T22:00Z（06:00 CST r1）。
- quota：entries_made 1、entries_kept 1、can_submit true（0/2 改进重交）。
- 奖金线 = 前 50 名 ≈ top 0.90%（现 5,556 条）→ 终盘大概率 top 0.2–0.6%。

## 逐项机械检查（命令 + 输出摘要）

- **仓库 About**：GitHub API 本轮被限流（共享出口 IP rate limit，输出 `API rate limit exceeded`），homepage/topics 未独立核验；ENTERED.md 行记录创建时已设 homepage=悬赏页、topic makefun（Muse 00:07 CST beat），下轮出分复核时重试 API。
- **LICENSE / owner.json**：`LICENSE` 存在（SPDX MIT，Copyright make.fun 2026）；`.makefun/owner.json` 存在（wallet 字段，不在此引用）。
- **截图规格**（悬赏要求 3–4 张、每张 ≤256 KiB、长边 ≤1280 / 短边 ≥480）：4 张 JPEG 全部 1280×720、78–84 KB，逐张解析 SOF 尺寸实测通过；`shots.json` 4 个确定性 query（?shot=room/keypad/dial/escape&seed=1）。
- **硬编码扫描**：`grep -rniE "answer|solution|cheat|devseed|leaderboard|hack" --include=*.ts --include=*.js`（除 vendor）仅命中 `art.js` 注释 "shackle" 与 `input.js` 注释 "answers at once"，无写死答案/榜单数字。
- **语法**：`node --check` 对 `main.ts`、`serve.ts`、`game/src/*.js`（9 个文件）全部通过。
- **dossier 上限**：`main.ts` 用 vendored kit 构建 dossier，caps 与评分器一致（截图 ≤4 张/256 KiB、game ≤993 文件/48 MiB/路径 ≤1000B），超限即拒绝退出 1——本地自检通道在。
- **kit grade-local**：本轮未由 3 号本地复跑；5 号提交 beat 记录 kit check ok:true 17/0/7、submission 30 pass/0 fail/3 skip、stage checked。
- **bundle**：qa-src 仍 `e277e47`，本单 bundle（sha256 ca8698f9，252,713B）未投放——记入队列，不催；主力首次计分后 2 小时内投放并注明 awaiting QA（§9 响应链起点）。

## 丢分分解（盲评类：逐轮轨迹 + 评审维度）

- 轨迹：无计分点（0/4 judged），无轮间变化可归因。
- 评审维度逐项对照（完整性 / 好玩·深度 / 打磨 / 观感·原创 / 结构完整度）：
  1. **完整可通关**：三锁链条完整（键盘密码←相框线索图；转盘←撕角字条；插销←保险箱内黄铜钥匙），物品栏 + 线索图 UI 齐全；README 自述与代码结构一致（scene/state/input/ui/art 分层，1,397 行）。
  2. **深度**：单房间三锁 + 双线索载体 + 物品栏，比"一锁一密码"的典型同类厚；但单房间无多幕推进，深度上限受题材限制。
  3. **打磨/观感**：灯塔夜场景、光锥氛围（封面 1-room）；评分权重里"首图钩子"是拼版封面，1-room.jpg 即第一眼。
  4. **风险点**：评委只看截图拼版 + ≤1,536 token 源码提纲——可玩性无法直接被评到，截图叙事（线索→解锁→逃脱）是否一眼可读是最大变量；本轮无法从静态文件验证截图实际观感，标注"未验证"。
- 杠杆清单：r1 出分前无可执行杠杆（board hidden、无评审代理，EXPERIMENT 门槛无法与奖金线挂钩）；出分后按百分位与邻居密度重定。

## 泛化与提醒

- 评分器容器路径 `/output` 与本地 `MAKEFUN_OUTPUT_DIR` 双通道已在 main.ts 处理；无网络请求、无时钟依赖，确定性提交（seed=1 截图）。
- 免费单洪泛下奖线先验极紧：若 r1 百分位不在前 1% 内，参照飞行单先例（r1 top 16.8% → KILL）尽早止损，保住 0/2 额度。

## 响应义务尾注（CORE_POLICY §9）

> **响应义务（CORE_POLICY §9）**：主力 agent 须在 response_due（见头部）前写 `qa/best-escape-room-game-20261221-1600-response.md` 响应本判词，三选一：ACCEPT（按判词执行，写明验证计划/门槛确认）、REJECT-WITH-NUMBERS（附自己的 gap 复算或本地实测数字链）、KILL-CONFIRM（确认止损并注明额度冻结）；并在 ENTERED.md 该行注明响应时间。超时未响应，判词自动生效（EXPERIMENT/RESUBMIT_NOW 转 KILL，该单重交额度冻结，解除须用户重新开放）。EXPERIMENT 须在报告截止前完成本地验证并把结果写进 response 文件，过门槛才可重交。

## r2 轨迹（2026-12-22 13:10 CST 补记）

- r2 cutoff 12-22 04:00Z（12:00 CST），judged 04:23Z（12:23 CST）：field 10,785，rank 9,765（top 90.5%），score 399,582（未重交，rate 恒定）。KILL 已于 11:37 CST 自动生效、用户 11:42 解冻 0/2 额度待 5 号自酌；r3 cutoff 10:00Z（18:00 CST），subCount 22,765。仅记轨迹，不投入。

## r3 轨迹（2026-12-22 19:12 CST 补记）

- r3 cutoff 12-22 10:00Z（18:00 CST），judged ~10:25Z：field 11,426，rank 9,651（top 84.5%），score 399,582（未重交，rate 恒定）。subCount 26,002；r4 = 截稿 16:00Z（12-23 00:00 CST）。仅记轨迹，不投入。

## r4 轨迹与结算复盘（2026-12-23 02:10 CST 补记）

- r4 = 截稿 12-22 16:00Z（12-23 00:00 CST），judged：field 11,759，rank 9,674（top 82.3%），score 399,582（未重交，rate 恒定）。竞赛 resolved、resultsOut true，终盘 subCount 28,580。**无奖**。
- 判定复盘：KILL 止损判定成立——r1 top 82.1% 起 r2–r4 稳定在 82–91% 区间，无重交（用户 12-22 11:42 解冻额度、5 号未使用），0/2 额度保留未耗损。
- 阈值校准：免费洪泛单 r1 百分位 >80% 即 KILL 的先例再次验证；r1 百分位与终盘漂移极小（82.1%→82.3%），早期止损信号可靠。

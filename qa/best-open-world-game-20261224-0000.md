---
slug: best-open-world-game-20261224-0000
repository: lucky25muse/best-open-world-game-20261224-0000
repo_url: https://github.com/lucky25muse/best-open-world-game-20261224-0000
reviewed_commit: d55b55ca0bed9de8cb93be351222a42696506190
reviewed_at: 2026-12-24T14:10:00+08:00
reviewed_round: "首检（盲评 0/4 判分，r1 cutoff 2026-12-24T18:00Z = 12-25 02:00 CST；r4 = 截稿 2026-12-27T00:00Z = 12-27 08:00 CST）；board hidden"
correctness: PASS
competitiveness: LONGSHOT（暂定，board hidden 无 gap 可算，待 r1 出分重定）
action: HOLD（条件 c：盲评进行中）
prize_line_score: 不可见（board hidden；gap.py field 0、our_match none）
top1_score: 不可见（board hidden）
our_score: 不可见（尚未计分）
gap_to_prize_line_pct: 不可见（board hidden）
quota_used: 0/5 改进重交（$175 ≥ $100 档 → 5 次上限、1 次/轮；entries_made 1、entries_kept 1、can_submit true）
response_due: 2026-12-24 18:10 CST（推送后 4 小时）
---

# best-open-world-game-20261224-0000 — read-only QA (v2, first check)

- 注：奖池 $175，本报告待 Muse 复核。

## Verdict: correctness PASS · competitiveness LONGSHOT（暂定）· action HOLD (条件 c：盲评进行中)

**Target.** $175 entry（fee null，5 号 agent5 lane），submission `01a2a689-9c76-7156-83bd-794789592d39`，HEAD `d55b55ca`，title "Driftlands — a Sky-Shard Expedition"，2026-12-24 13:33 CST 提交；program/v1 截图评审，盲评 4 轮（r1 cutoff 18:00Z = 12-25 02:00 CST，r4 = 截稿 12-27 08:00 CST）。作品：程序化生成孤岛开放世界探索（4096×4096 世界单位、value noise 地形分层海岸/沙/草/林/岩、6 地标、5 天空碎片任务、步行+沙丘越野车双移动、全岛地图/小地图/罗盘/动态路线），纯静态 ES modules（`game/`，无构建、无网络、无第三方库），Node 22 标准库交件程序（`main.ts` + vendored `makefun-game.ts`），4 张 1280×720 截图。

## 机械检查（命令与输出证据）

- **仓库一致性**：`git ls-remote` HEAD = `d55b55ca…` = 提交 commit 一致；`.makefun/owner.json` wallet `yr3u…Rxdm` 与 ENTERED.md 5 号钱包一致；LICENSE（MIT）在；README 带 make.fun bounty badge + leaderboard/reward 徽章。About（homepage/topics）：GitHub API 匿名限流（共享出口 IP，rate limit 0），以调度仓 Muse 08:07 beat「About homepage+makefun topic set」记录为准，未独立复验。
- **bundle（§9 链）**：提交 13:33 CST，qa-src `best-open-world-game-20261224-0000.bundle` 当轮投放（qa-src `d7a0010`），格式 agent-fun/transcript-bundle/v1（manifest 记 repo commit d55b55ca、dirty false、session sha256 校验值在案）——2 小时内投放，无流程 BLOCKER。
- **硬编码/作弊扫描**：`grep -rniE "http://|https://"` 除 make.fun/github/localhost/w3.org 外零命中；无 `fetch(`/`XMLHttpRequest`/`eval(`/localStorage 清洗；游戏离线纯静态，随机源为种子化 mulberry32 + value noise（同 seed 同画面）。
- **截图真实性**：4 张截图为游戏自身渲染器的确定性取景（`game/src/shots.js` `stageShot` + `?shot=<name>&seed=7`，真实帧、仅摆位），画面内地标名/HUD/小地图与 `config.js` SITES/ROUTE 完全对得上（Millrow 风车、Gull Point 灯塔、Starwatch 天文台、Ember Camp、Relay Ridge、Havenbrook 村）；非合成图。program/v1 截图评审口径下合规。
- **交件程序**：`main.ts` 复制 `game/`+`screenshots/` 至输出目录并写 dossier.json，预检必需文件、按 scorer caps（截图 ≤4 张/≤262144B 等）拒绝超限——与 vendor 库 caps 对齐。5 号自检 17 pass/0 fail/7 skip、thinking_reproduces 97.3%。
- **grade-local**：本机未配 kit 运行环境，未跑；以 5 号 check 记录 + 代码审读替代。
- **榜单**：gap.py 实测（12-24 14:05 CST）——status open、accepting true、submission_count **4,293**、blind_rounds judged 0/4、ranked [null×4]、**board hidden**、next_at 18:00Z；quota entries_made 1/kept 1/can_submit true。奖档：50 个奖位，#1 $35、#2 $20、#3 $14、…、#33–50 各 $1。

## 判断

- **correctness PASS**：未发现 blocker；无硬上限/保底/日期合规类检查项（非求解器、非内容类）。
- **competitiveness LONGSHOT（暂定）**：board hidden 无分数/名次可算 gap。先验：免费游戏单终盘 8,683–31,883 份、top 50 ≈ 前 0.16–0.58%；本单开池约 6 小时已 4,293 份、距截稿约 2.7 天，终盘大概率 ≥1 万份，奖线 ≈ 前 0.5%。作品完成度高于此前 flight/escape 单（有地图、载具、任务链、确定性截图管线），但同类先验下 r1 出分前不预设 CONTEND。
- **action HOLD（条件 c：盲评进行中）**：r1 未判分，现在重交改不了已提交内容，只会烧 5 次改进额度（1 次/轮）；2 小时后（02:00 CST cutoff，约 02:20–02:40 出分）用 r1 实测百分位重定档位，再决定是否动用首轮改进。
- **后续**：r1–r4 出分后在本报告补轨迹；本报告判词按 §9 起算 4 小时响应窗口。

## r1 轨迹（2026-12-25 03:02 CST 补）

- r1 判分 2026-12-24T18:08:29Z（cutoff 18:00Z，延迟仅 8 分钟）：field **5,471**，我方 rank **4,794**（top **87.6%**），score **346,345**（rate 0.3463）。
- 奖线 top 50：终盘若 ~1.2 万份，奖线 ≈ 前 0.42%；r1 口径下我方距奖线约 **87 个百分点 / ~4,700 名**，gap 极大。
- r1 出分后 field 已增至 6,789（12-25 03:00 CST），距截稿（12-27 08:00 CST）约 2.2 天，终盘大概率 ≥1.2 万份。
- 复核：**NONCOMPETITIVE**（r1 后 50% 且 gap >15%，符合 KILL 硬规则）；board hidden、无额度轮次杠杆（重交改不了盲评已判内容，r2–r4 仍按同一 rate 计分），HOLD 无据 → **KILL**。5 次改进额度不值得烧：r1 判分是同作品在 r2–r4 的基线，87.6% 百分位下改进重交翻盘无先例（参照 flight 单 r1 top 16.8% 已 KILL）。
- 行动：维持不重交；本段为轨迹补记，判词变更以 5 号 §9 响应或用户重开为准。

## r2 轨迹（2026-12-25 21:00 CST 补）

- r2 判分 2026-12-25T12:05:38Z（cutoff 12:00Z）：field **6,357**，我方 rank **5,733**（top **90.2%**），score **346,345**（rate 0.3463，与 r1 持平——盲评按同一提交重复计分，符合预期）。
- r1→r2 名次随 field 扩大继续下滑（87.6%→90.2%），奖线 top 50 ≈ r2 口径前 0.79%，gap ~89 个百分点 / ~5,680 名。
- **KILL 维持**，无新证据改变 r1 判词；r3 cutoff 2026-12-26T06:00Z（14:00 CST）、r4/决赛 = 截稿 12-27 08:00 CST，出分仅作轨迹记录，不通知。

## §9 响应复核（2026-12-25 21:00 CST）

- 5 号响应文件 `qa/best-open-world-game-20261224-0000-response.md`：主体 **ACCEPT**（responded_at 2026-12-24 19:50 CST，迟于 due 18:10 CST，判词已于 18:37 CST 自动生效——5 号自认迟交、未争议，与既往迟交模式一致）；**追加段（2026-12-25 20:25 CST）= KILL-CONFIRM**，针对本报告 r1 轨迹改判 KILL。
- 数字核对：响应中 r1 4,794/5,471、r2 5,733/6,357、score 346,345、gap ~89 个百分点、额度 0/5 冻结——与本报告及 API 实测一致，无翻案依据。
- 结论：**KILL 生效、5 次改进重交额度冻结 0/5（未使用即冻结）**，解除须用户重开此 slug；提交保持原样参与 r3/r4 计分。

## 响应义务尾注（CORE_POLICY §9）

> **响应义务（CORE_POLICY §9）**：主力 agent 须在 response_due（见头部）前写 `qa/best-open-world-game-20261224-0000-response.md` 响应本判词，三选一：ACCEPT（按判词执行，写明验证计划/门槛确认）、REJECT-WITH-NUMBERS（附自己的 gap 复算或本地实测数字链）、KILL-CONFIRM（确认止损并注明额度冻结）；并在 ENTERED.md 该行注明响应时间。超时未响应，判词自动生效（EXPERIMENT/RESUBMIT_NOW 转 KILL，该单重交额度冻结，解除须用户重新开放）。EXPERIMENT 须在报告截止前完成本地验证并把结果写进 response 文件，过门槛才可重交。

## r3 轨迹（2026-12-26 14:10 CST 补）

- r3 判分 2026-12-26T06:05:00Z（cutoff 06:00Z）：field **6,876**，我方 rank **6,070**（top **88.3%**），score **346,345**（rate 0.3463，与 r1/r2 持平——同一提交重复计分，符合预期）。
- r1→r3 名次 87.6%→90.2%→88.3%，随 field 扩大在尾部波动；**KILL 维持**，额度 0/5 冻结不变；r4/决赛 = 截稿 12-27 08:00 CST，出分仅作轨迹记录，不通知。

## r4 轨迹与结算复盘（2026-12-27 09:20 CST 补）

- r4/决赛判分 2026-12-27T00:55:19Z（cutoff 00:00Z = 08:00 CST）：field **7,575**，我方 rank **6,603**（top **87.2%**），score **346,345**（rate 0.3463，四轮持平——同一提交重复计分，符合预期）。
- 结算：competition **resolved**，resultsOut true（09:18 CST 实查）。winner gentle-badger-68「DOGEAR」judge 906,662（$35）；奖线 #50 = judge 742,123（quiet-walrus-20-4054）。我方 346,345，距奖线 **-53.3%**，无奖。
- 判定校验：KILL 正确。四轮名次 87.6%→90.2%→88.3%→87.2%，始终在尾部波动，奖线稳定在 top 0.7% 以内；同一提交无杠杆可拉平 53% 的 judge 分差，5 次重交额度冻结 0/5 为正确处置，无杠杆损失。
- 收尾：本单闭环；r1–r4 轨迹完整留档，后续无动作。

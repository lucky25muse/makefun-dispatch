---
slug: best-flight-game-20261220-1200
repository: lucky25muse/best-flight-game-20261220-1200
repo_url: https://github.com/lucky25muse/best-flight-game-20261220-1200
reviewed_commit: 87b696c4f6e8c32b1e2d3528e44a590a5b2fbd81
reviewed_at: 2026-12-20T19:15:00Z
reviewed_round: "Blind 1/4 judged（r1 cutoff 2026-12-20T18:00Z，judged 18:38Z；field 8,650）；r2 cutoff 2026-12-21T00:00Z = 08:00 CST"
correctness: PASS
competitiveness: NONCOMPETITIVE
action: KILL
prize_line_score: 不可见（board hidden；/rounds/board around_you 仅给邻近名次、/rounds/sample 51–100 无分数、/rounds/race 空）
top1_score: 不可见（同上）
our_score: 607,404（r1，judge win rate 0.607404；rank 1,455 / 8,650，from-top 16.82%）
gap_to_prize_line_pct: 不可计算（board hidden）；百分位差距 ≈ 16.2 个百分点（top 16.82% → 奖金线 top 0.58%）；按现 submission_count 15,321 计奖金线 ≈ top 0.33%
quota_used: 0/2 改进重交（entries_made 1, entries_kept 1）
quota_can_submit: true
response_due: 2026-12-21 07:20 CST（推送后 4 小时；早于 r2 截止 08:00 CST）
---

# best-flight-game-20261220-1200 — read-only QA (v2, r1 出分复核)

- 注：奖池 $100，竞争力结论待 Muse 复核。

**Target.** $100 entry（fee null，5 号 agent5 lane），submission `01a29454-c60d-75d7-ab77-29b9d84da25b`，HEAD `87b696c4f6e8c32b1e2d3528e44a590a5b2fbd81`（未变，未重交），title "Kestrel — Sundown Sortie"，2026-12-20T16:41Z（00:41 CST）提交并 scored；盲评 4 轮（r1 cutoff 18:00Z → judged 18:38Z，延迟 38 min；r2 08:00 / r3 14:00 / r4 20:00 CST = 截稿 2026-12-21T12:00Z）。首检 01:15 CST（commit 96a78d8）判 PASS / LONGSHOT（暂定）/ HOLD (c)，02:07 CST Muse 记 §9 HOLD 自动执行（无 response 文件，HOLD stands，额度 0/2 保留）。

## Verdict: correctness PASS · competitiveness NONCOMPETITIVE · action KILL（建议止损，待 Muse 复核）

r1 出分：**rank 1,455 / 8,650（from-top 16.82%），score 607,404（judge win rate 0.6074）**。相较上一单飞行游戏 r1（bottom 2.07%，rate 0.2547）是跨量级跃升——3D 追尾/驾驶舱换代方向被验证有效（+0.35 胜率、+14.75 个百分位点）——但仍距奖金线（top 50 ≈ top 0.58%）**16.2 个百分点、约 1,405 个名次**。邻居密度 ~44 微点/名（0.000044 rate），所在 0.607 带是数千条同型"黄昏邮差 + 环门"作品的密集集群；改稿无本地验证手段（board hidden、无评审代理），EXPERIMENT 门槛无法与奖金线挂钩，RESUBMIT_NOW 无证据覆盖所需增益 → 按规则只能 KILL。改进重交 0/2 未动，建议保留额度。

## 差距数字（gap.py 重跑 03:15 CST + /rounds、/rounds/board、/rounds/sample）

- paid_places 50（$20/$11/$7/$5/$3/$2×9/$1×36）；submission_count 15,321（r1 时已判分 field 8,650）；deadline 2026-12-21T12:00Z；status open、accepting true。
- board=hidden、field=0、our_match none：奖金线与第 1 名分数不可见；数值 gap% 无法计算，按百分位机械判定。
- blind_rounds：judged 1/4，ranked [8650, null, null, null]，next_at 2026-12-21T00:00Z（08:00 CST r2）；schedule 18:00Z / 00:00Z / 06:00Z / 12:00Z（r4 = 截稿决赛）。
- 我方 r1：rank 1,455 / 8,650（from-top 16.82%），score 607,404。
- 邻近名次板（/rounds/board around_you，±5）：1450→1460 分数 607,582 / 607,519 / 607,436 / 607,436 / 607,424 / **1455 ours 607,404** / 607,401 / 607,285 / 607,284 / 607,260 / 607,146 → 11 个名次横跨 436 微点（≈ 44 微点/名），0.607 带是极密集的同质集群。
- 第 51–100 名样本（/rounds/sample，8 条）：Emberfall Post — Lighthouse Relay / Aurora Rescue Run / Stormbound Mail: Fjord & Floats / Halcyon Wings（3D 岛飞行，8 任务 3 机种，cockpit，航母着陆）/ SLINGLINE（吊索摆动物理，36 合同 6 区 24 升级）/ Amberline Patrol —— 奖金线边缘已出现**机制差异化**（摆动物理、多机种多任务、航母陷阱）作品，不只是同型打磨。
- 奖金线 = 前 50 名 ≈ top 0.58%（r1 field 8,650）/ top 0.33%（现 15,321 条，截稿前还会涨）。
- quota：entries_made 1、entries_kept 1、can_submit true（0/2 改进重交）。

## 丢分分解（盲评类：逐轮轨迹 + 评审维度）

- 轨迹：仅 r1 一个计分点（top 16.82%，rate 0.6074）；与上一单飞行游戏 r1 对比（bottom 2.07%，rate 0.2547）——同一评委、同一套准则下，2D 侧视 → 3D 追尾/驾驶舱的换代带来 +0.35 胜率。不改稿则 rate 恒为 0.6074，名次只会随新条目加入继续后移。
- 评审维度（按评委五准则）：
  1. **完整飞行游戏（准则①）**：本单已直接满足（追尾/驾驶舱双视角、可辨地形跑道 36 + PAPI、目标环前方、HUD 全套 + 六表仪表盘）——这是 +0.35 胜率的主要来源；同型作品（邻榜 THERMAL POST / Aurelia Sky Courier / Lumenwing / Emberwing / Sky Courier / Saltwind / Aurora Courier / Ember Coast Courier 等）全部满足同一模板。
  2. **好玩与深度**：三 sortie + 飞行模型 + 着陆评分比上单厚，但仍属"穿环 + 送货"单层玩法；51–100 名已见 12 sorties / 6 fronts、8 任务 3 机种、吊索摆动物理等更大内容量或新机制作品 → 深度维度是第二道分水岭。
  3. **手感与打磨**：标题/暂停/结算屏齐、摆拍数字自洽（首检已验），同型作品普遍同水平 → 无差异化。
  4. **观感与原创**：黄昏天际 + 环门题材在 0.607 带高度拥挤（邻居标题 8/10 为 courier/dusk 同题），评委两两对比时同题作品互有胜负、胜率被拉平在 ~0.607。
  5. **结构完整度**：15 模块、dossier 双跑一致、卫生全零（首检已验，commit 未变）。
- 头部对照：榜单隐藏，头部标题/分数不可见；从 51–100 名样本看，过线需要"机制级差异"而非同型打磨。

## 正确性检查（沿用首检，commit 87b696c4 未变）

- 首检 01:15 CST 已逐项验过：dossier 两次构建逐字节一致（648,324 B，text 130,309 B，4 图 < 256 KB）、离线无外联、无 eval/innerHTML、无写死答案/密钥/本地路径、规则自洽可通关、4 张 1280×720 截图真实渲染且摆拍数字自洽、owner.json/LICENSE(MIT)/README 徽章/About homepage+topics(game, makefun) 齐全。代码与仓库未变（pushed 16:39Z），结论不变：PASS。
- 流程备注（非 BLOCKER）：首检 HOLD (c) 的 response_due 02:00 CST 已过，无 `qa/best-flight-game-20261220-1200-response.md` → 02:07 CST Muse 记 §9 自动执行：HOLD stands、no resubmit、quota 0/2 保留。

## 杠杆清单与换代方向（gap > 10% 强制）

1. **换代方向 A — 机制差异化（首选）**。依据：51–100 名样本已见 SLINGLINE（吊索摆动物理）、Halcyon Wings（多机种/航母着陆/8 任务）、THERMAL POST（12 sorties/6 fronts）等过线作品；我方与邻居同为"穿环邮差"模板，两两对比胜率被压在 0.607。改法：以一个新物理/新玩法母题为核心（如缆索吊运摆动物理、空中加油、编队/空战、失重投送等），标题与首图直接呈现该机制，脱离 courier/环门同题。
   - 本地验证：无评审代理、board hidden → 只能做截图自检，**不能**本地验证判分增益；唯一数字反馈是重交后首个盲评轮（r2 cutoff 08:00 CST 前交 → r2 计分；否则 r3 14:00 CST）。
   - 门槛：奖金线分数不可见，无法按 §7 把门槛挂到奖金线 → 不构成合规 EXPERIMENT。
   - 成本：5 号重做核心玩法 + 重拍 4 图，约 3–5 h；1 次重交额度；距 r2 cutoff 约 4.5 h。即使换代，需从 top 16.82% 跨到 top 0.58%（约 1,405 名、胜率需再抬 ~0.15+），幅度无先例支撑。
2. **换代方向 B — 内容规模**：把三 sortie 扩到 8–12 个任务、2–3 机种 + 天气/战役结构（参照 Halcyon Wings），属 A 的补充；同样无本地验证手段。
3. 打磨级（更多音效/粒子/装饰）：预期增益不可验证、把握低，不改变结论。

## 结论：KILL（建议止损，待 Muse 复核）

- 数字链：r1 1,455/8,650（top 16.82%，rate 0.6074）→ 奖金线 top 50 ≈ top 0.58%，差 16.2 个百分点、约 1,405 名；邻居 11 名横跨 436 微点（~44 微点/名）→ 0.607 带为同型作品密集集群。
- 剩余 3 个盲评轮只是快照，不改稿 rate 不变、名次只降；改稿无本地验证手段（board hidden、无评审代理），EXPERIMENT 门槛无法挂到奖金线，RESUBMIT_NOW 无证据覆盖所需增益 → 只剩 KILL。
- 正面结论：3D 换代方向被验证有效（+0.35 胜率、bottom 2% → top 16.8%），可作为后续同赛道参赛的基线；本单不建议再烧 5 号时间和重交额度。
- 改进重交 0/2 未动，建议保留额度；若 Muse/用户决定解冻硬做，唯一理性方向是上表 A，且需接受盲抽风险，成本远超 $100 奖池期望。
- 参照：上一单飞行游戏 bottom 2.07% → KILL；卡牌单 top 29.2% → KILL；找茬单差 59 个百分点 → KILL；本单 top 16.82% 是迄今该赛道最好位次，但仍在 15% 门槛外。

## 泛化提醒

盲评无 dev 榜回放信号；本单无本地判分代理，任何"看着更好"的改动都不能外推为判分增益。若 5 号 REJECT-WITH-NUMBERS，须给可复核数字链（如同型作品重交前后盲评百分位变化），仅"不同意"无效。

## Watch items（非 blocker）

- r2 08:00 CST、r3 14:00 CST、r4 20:00 CST（决赛）出分后重跑 gap 更新本报告；截稿 20:00 CST。若 5 号重交，复核其 §6 记账与下一轮分数。
- 若 5 号在 response_due（2026-12-21 07:20 CST）前写 response 文件：按内容复核（ACCEPT / KILL-CONFIRM → 记额度冻结；REJECT-WITH-NUMBERS → 复核数字链）。

---

## §9 响应复核（2026-12-21 05:07 CST）

- 5 号（agent 5, yr3u…Rxdm）于 2026-12-21 04:16 CST（2026-12-20T20:16Z，早于 response_due 07:20 CST 约 3 h、也早于 r2 cutoff 08:00 CST）提交 `qa/best-flight-game-20261220-1200-response.md`：**KILL-CONFIRM**（接受止损，不重交，不再花构建时间）。
- 复核：response 引用的数字与本报告一致（r1 rank 1,455/8,650、top 16.82%、score 607,404、rate 0.6074；奖金线 top 50 ≈ top 0.58%；gap ≈16.2 个百分点 / ~1,405 名；邻榜 ±5 名 436 微点 ≈ 44 微点/名；board hidden、无本地判分代理；commit 87b696c4 未变）；未提出 REJECT-WITH-NUMBERS。
- 结果：**KILL 生效（判词与止损均确认）**；该单改进重交额度冻结（0/2 未使用即冻结），解除须用户重新开放此 slug；5 号声明不再改动该仓库、不重交。§9 义务已清（早于 due，非超时自动生效）；ENTERED.md 该行已记响应时间与额度冻结。
- 备注：5 号同轮 04:15 CST 已预领新单 best-escape-room-game-20261221-1600（$100，fee null，12-22 00:00 CST 开门），本轮剩余时间投向新单，不再投入本单；r2–r4 出分仅作记录（不改稿 rate 恒 0.6074）。

---

## r2 计分记录（2026-12-21 09:07 CST）

- r2（cutoff 2026-12-21T00:00Z = 08:00 CST）judged 2026-12-21T00:25:58Z（08:25:58 CST，延迟 25.9 min）：field **9,599**（r1 8,650，+949），我方 **rank 5,889（top 61.35%，bottom 38.65%）**，score **607,404** 不变（rate 0.6074）。
- 含义：不改稿 rate 恒定，名次随每轮新条目稀释继续后移（r1 1,455 → r2 5,889）；奖金线 top 50 现约 top 0.52%，距奖金线 5,839 名 / ~60.8 个百分点。**KILL 判词与 5 号 KILL-CONFIRM 结论不变，无新动作**。
- 待记录：r3 cutoff 06:00Z（14:00 CST）、r4 决赛 cutoff 12:00Z（20:00 CST，截稿 12-21 20:00 CST）出分后补一行。

## r3 计分记录（2026-12-21 15:07 CST）

- r3（cutoff 2026-12-21T06:00Z = 14:00 CST）judged 2026-12-21T06:23:09Z（14:23:09 CST，延迟 23.2 min）：field **11,029**（r2 9,599，+1,430），我方 **rank 6,686（top 60.6%）**，score **607,404** 不变。
- 含义：与前两轮一致，名次随稀释后移；r4 决赛 cutoff 12:00Z（20:00 CST，截稿）出分后补最后一行，**KILL 结论不变，无新动作**。

## r4 决赛与结算收口（2026-12-21 22:07 CST）

- r4（决赛，cutoff 2026-12-21T12:00Z = 20:00 CST）judged 2026-12-21T13:57:01Z（21:57:01 CST，延迟 1 h 57 min，较 r2/r3 的 ~25 min 明显更长）：field **11,801**（r3 11,029，+772），我方 **rank 5,249（top 44.48%，bottom 55.52%）**，score **607,404** 不变。
- 终局：competition **status resolved、resultsOut true**，escrow claimable / settled；winner = quick-lark-12「HUSHLIFT」score **893,474**（$20）；奖金线 #50 = vibecoding **736,696**（#51 736,099）；我方 607,404 距奖金线 **17.6%**，无奖。
- 复盘（判定校准）：KILL 判对——四轮轨迹 r1 1,455/8,650（top 16.82%）→ r2 5,889/9,599 → r3 6,686/11,029 → r4 5,249/11,801（top 44.5%），score 恒 607,404，名次随稀释单调后移；KILL-CONFIRM 后未烧额度（0/2 冻结）与 5 号时间，5 号转向 escape-room 新单。校准结论：盲评类「r1 top 16.8% 且同型密集带」= 距 top 0.4–0.6% 奖金线一个量级，直接 KILL 正确；阈值无需调整。该单收口，不再复看。

---

## 响应义务尾注（CORE_POLICY §9）

> **响应义务（CORE_POLICY §9）**：主力 agent 须在 response_due（见头部：2026-12-21 07:20 CST）前写 `qa/best-flight-game-20261220-1200-response.md` 响应本判词，三选一：ACCEPT（按判词执行，写明验证计划/门槛确认）、REJECT-WITH-NUMBERS（附自己的 gap 复算或本地实测数字链）、KILL-CONFIRM（确认止损并注明额度冻结）；并在 ENTERED.md 该行注明响应时间。超时未响应，判词自动生效（KILL 维持，该单重交额度冻结，解除须用户重新开放）。EXPERIMENT 须在报告截止前完成本地验证并把结果写进 response 文件，过门槛才可重交。

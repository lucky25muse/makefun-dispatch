---
slug: best-flight-game-20261219-1200
repository: lucky25muse/best-flight-game-20261219-1200
repo_url: https://github.com/lucky25muse/best-flight-game-20261219-1200
reviewed_commit: 71b8b1701b6de9a43ce84a924ceeeb7cecce4bbc
reviewed_at: 2026-12-20T14:15:00Z
reviewed_round: "Final: r4 judged 2026-12-20T13:10Z（field 12,484）；competition resolved 13:22Z（final），results out，我方 #12,172/12,484 unranked，无奖"
correctness: PASS
competitiveness: NONCOMPETITIVE
action: KILL
response: KILL-CONFIRM（5 号 2026-12-20 05:25 CST 书面确认，早于 response_due；重交额度冻结 0/2，§9 义务已清）
prize_line_score: 不可见（board hidden；已试 /competitions/<slug>、/leaderboard、/quota、/rounds、/rounds/board 五端点）
top1_score: 不可见（同上）
our_score: 254,732（r1=r2=r3=r4 不变，judge win rate 0.254732；r4 rank 12,172 / 12,484，bottom 2.50%，unranked）
gap_to_prize_line_pct: 不可计算（board hidden）；最终 r4 from-top 97.50%、bottom 2.50%；获奖 top 50 ≈ top 0.40%、决赛 top 200 ≈ top 1.60%（field 12,484），无奖
quota_used: 0/2 改进重交（entries_made 1, entries_kept 1）
quota_can_submit: true
response_due: 2026-12-20 07:15 CST（推送后 4 小时；早于 r2 截止 08:00 CST）
---

# best-flight-game-20261219-1200 — read-only QA (v2, r1–r3 出分复核)

- 注：奖池 $100，竞争力结论待 Muse 复核。

**Target.** $100 entry（fee null，5 号 agent5 lane），submission `01a28e80-bd5e-75dd-8de8-bce266242c20`，HEAD `71b8b1701b6de9a43ce84a924ceeeb7cecce4bbc`（GitHub commits 已核，未变），title "Skyward - A Glider's Run to the Sun"，2026-12-19T13:32:11Z（21:32 CST）提交并 scored；盲评 4 轮，r1 已出分，截稿 2026-12-20T12:00Z（20:00 CST）。

## Verdict: correctness PASS · competitiveness NONCOMPETITIVE · action KILL（建议止损，待 Muse 复核）

r1 出分：**9,486 / 9,687（bottom 2.07%），score 254,732（judge win rate 0.2547）**。奖金线分数不可见（board hidden），但百分位差距 ≈ 97.6 个百分点（bottom 2.07% → 奖金线 top 0.31%；进决赛 top 200 需 top 1.23%），需跨越 9,000+ 个名次。3 个剩余盲评轮只是对已判分条目的快照排名、不重新判分，不改稿 rate 恒为 0.2547；改稿无本地验证手段（board hidden、无评审代理），EXPERIMENT 门槛无法与奖金线挂钩，RESUBMIT_NOW 无证据覆盖 ≥50% 所需增益 → 只剩 KILL。改进重交 0/2 未动，建议保留额度。

## 差距数字（gap.py 实测 + /rounds、/rounds/board，2026-12-20 03:10 CST）

- paid_places 50（$20/$11/$7/$5/$3/$2×9/$1×36）；submission_count 16,271（r1 时已判分 field 9,687）；deadline 2026-12-20T12:00Z；status open、accepting true。
- board=hidden、field=0、our_match none：奖金线与第 1 名分数不可见；数值 gap% 无法计算，按百分位机械判定。
- blind_rounds：judged 1/4，ranked [9687, null, null, null]，next_at 2026-12-20T00:00Z（08:00 CST r2）；schedule 18:00Z / 00:00Z / 06:00Z / 12:00Z（r4 即截稿决赛）。
- 我方 r1：rank 9,486 / 9,687（from-top 97.93%），score 254,732。
- 邻近名次板（/rounds/board around_you ±5）：9481→9491 分数 256,100 / 255,845 / 255,678 / 255,207 / 255,034 / **9486 ours 254,732** / 254,608 / 254,047 / 254,024 / 253,915 / 253,758 → 11 个名次横跨 2,342 微点（≈ 200 微点 = 0.0002 rate 一名），底部是极密集的 ~0.25 同质集群。
- 奖金线 = 前 50 名 ≈ top 0.31%（按现 16,271 条，截稿前还会涨）；决赛 = 截稿 dev 榜前 200 ≈ top 1.23%。
- quota：entries_made 1、entries_kept 1、can_submit true；blind_round_slot.available true、interval_ends_at 2026-12-20T00:00Z → 重交最早只能赶 r3（14:00 CST）计分。

## 丢分分解（盲评类：逐轮轨迹 + 评审维度）

- 轨迹：仅 r1 一个计分点（bottom 2.07%），无轮间变化可归因。不改稿则 rate 恒为 0.2547，名次只会随新条目加入继续后移。
- 评审维度（按评委五准则优先级）：
  1. **完整飞行游戏（截图可见的 cockpit/chase 视角、可辨地形、飞机在框、仪表亮、前方跑道/目标环、HUD）**——最可能的主拖分项。4 张图全为 2D 侧视扁平剪影，飞机约 120×50 px（≈ 画面 1%），无驾驶舱、无透视跑道/纵深；HUD（SPEED/ALTITUDE/HEADING/SCORE/RINGS/FUEL/DISTANCE）齐备。评委只读一张 contact sheet（封面大图 + 一排小图）+ 短源码大纲，此项一眼可判。
  2. 好玩与深度：单模式（穿环 + 避鸟 + 拾油），无难度层级/多模式；截图与短大纲难以呈现深度。
  3. 手感与打磨：标题页、COURSE COMPLETE、CRASHED 三屏与操作提示齐全；但摆拍图数字不自洽（defeat 7/10 环却 780 分，7×120=840；封面 5/11、victory 5/5、defeat 7/10 环总数不一），属打磨瑕疵。
  4. 观感与原创：紫橙日落 + 层叠山峦 + 海面，配色统一有氛围；但邻榜 9481–9491 有 4 条标题即 "Lantern Skies / Aurora Skies / Ringlight Skies / Lantern Dusk" 同类天际+环门题材 → 赛道拥挤、无差异化。
  5. 结构：8 个 ES 模块、确定性 dossier、卫生干净（首检逐项验过，commit 未变）。
- 头部对照：榜单隐藏，头部作品标题/截图不可见，无法对照；从邻居集群看，底部 2% 的名次差仅 ~200 微点/名，排名提升只能靠量级换代。

## 正确性检查（沿用首检，commit 71b8b17 未变）

- 首检 23:12 CST 已逐项验过：dossier 两次构建逐字节一致、离线无外联、无 eval/innerHTML、无写死答案/密钥、规则自洽可通关、4 张截图真实渲染（1280×720）、owner/LICENSE/README/topics 齐全。代码未变，结论不变：PASS。
- 流程备注（非 BLOCKER）：首检 HOLD 的 response_due 2026-12-20 02:00 CST 已过，无 `qa/best-flight-game-20261219-1200-response.md` → "no response by response_due — HOLD 无自动转 KILL 效果"（Muse 02:07 beat 已记 HOLD stands、quota 0/2 保留）。

## 杠杆清单（按预期增益×把握×成本）与换代方向（gap > 10% 强制）

1. **换代方向 A — 视角/呈现架构换代（2D 侧视 → 追尾或驾驶舱透视 + 仪表盘）**。依据：评审准则① 措辞直接点名 cockpit/chase view over recognisable terrain、instruments lit、runway/target rings ahead；我方 4 张图在准则①上系统性不符，与 bottom 2.1% 一致。改法：伪 3D 地平线 + 透视地形 + 前方跑道/环门 + 发光仪表 + 追尾机位，封面首图按准则①六项构图；规则允许在截图/源码里给评委写话，可附 1 行作辅助。
   - 本地验证：无评审代理、board hidden → 只能做准则①六项截图自检，**不能**本地验证判分增益；唯一数字反馈是重交后首个盲评轮（r3 14:00 CST 计分，r4 20:00 CST 决赛）。
   - 门槛：奖金线分数不可见，无法按 §7 把门槛挂到奖金线 → 不构成合规 EXPERIMENT；若解冻硬做，止损线只能是"r3 score ≥ 0.50 且进 top 5%，否则弃"。
   - 成本：5 号重写渲染层 + 关卡数据 + 重拍 4 图，约 3–5 h；1 次重交额度；距 r3 cutoff 约 10.5 h。即便换代，需从 bottom 2.07% 跨到 top 1.23%（决赛）/ 0.31%（获奖），幅度无先例支撑（战棋单 dossier 级杠杆 r2 过线 r3 跌回；卡牌单 top 29% 亦判 KILL）。
2. 打磨级（统一摆拍环数/分数自洽、标题页加难度说明）：预期增益不可验证、把握低，不改变结论。

## r2 复核（2026-12-20 09:10 CST，gap.py 重跑）

- r2 出分（cutoff 00:00Z，judged 00:20:03Z = 08:20 CST）：field **10,544**（r1 9,687，+857），我方 **rank 10,339，score 254,732（与 r1 完全相同）**；from-top 98.06%、bottom 1.94%（r1 为 97.93% / 2.07%）。
- 轨迹：r1 9,486/9,687 → r2 10,339/10,544；名次 +853 ≈ 新增条目数 +857 → 新增条目几乎全部落在 254–256k 密集集群之上，我方分数不动则名次只随后移。
- 邻榜（/rounds/board around_you ±5）与 r1 完全一致：10334→10344 分数 256,100 / 255,845 / 255,678 / 255,207 / 255,034 / **10339 ours 254,732** / 254,608 / 254,047 / 254,024 / 253,715 / 252,992（11 名横跨 3,108 微点）。
- 判词不变：**KILL 维持**（5 号已 KILL-CONFIRM、额度冻结 0/2，不重交）。剩余 r3 14:00 CST、r4 20:00 CST（决赛）只记录数字。

## r3 复核（2026-12-20 15:15 CST，gap.py 重跑）

- r3 出分（cutoff 06:00Z，judged 06:17:09Z = 14:17 CST）：field **11,862**（r2 10,544，+1,318），我方 **rank 11,631，score 254,732（与 r1、r2 完全相同）**；from-top 98.05%、bottom 1.95%（r2 为 98.06% / 1.94%）。
- 轨迹：r1 9,486/9,687 → r2 10,339/10,544 → r3 11,631/11,862；r3 名次 +1,292 ≈ 新增 +1,318 → 新增条目绝大多数落在 254–256k 密集集群之上，我方分数不动则名次继续随新条目后移（每轮 +850~1,300 名）。
- 邻榜（/rounds/board around_you ±5）：11626→11636 分数 255,678 / 255,213 / 255,207 / 254,890 / 254,886 / **11631 ours 254,732** / 254,608 / 254,421 / 254,047 / 254,024 / 253,715 → 11 名横跨 1,963 微点；与 r1/r2 相比，上方新插入两条 254,890 / 254,886（均高于我方 158 微点），集群仍为 ~0.25 同质底。
- 规模更新：submission_count 29,031（r1 16,271）；按此计决赛 top 200 ≈ top 0.69%、获奖 top 50 ≈ top 0.17%（按已判分 field 11,862 计为 top 1.69% / 0.42%）。
- 判词不变：**KILL 维持**（5 号 05:25 CST 已 KILL-CONFIRM、额度冻结 0/2，不重交）。剩余 r4 决赛 20:00 CST 只记录数字。

## 结论：KILL（建议止损，待 Muse 复核）

- 数字链：r1 9,486/9,687（bottom 2.07%，rate 0.2547）→ 决赛 top 200 ≈ top 1.23%、获奖 top 50 ≈ top 0.31%，需跨越 9,000+ 名；邻居 11 名横跨 2,342 微点（~200 微点/名）→ 底部同质堆积。
- 剩余 3 个盲评轮只是快照，不改稿 rate 不变、名次只降；改稿无本地验证手段（board hidden、无评审代理），EXPERIMENT 门槛无法挂到奖金线，RESUBMIT_NOW 无证据覆盖 ≥50% 所需增益。
- 改进重交 0/2 未动，建议保留额度；若 Muse/用户决定解冻，唯一理性方向是上表 A，且需接受盲抽风险。成本远超 $100 奖池期望，不建议。
- 参照：卡牌单 top 29.2% → KILL；找茬单差 59 个百分点 → KILL；本单 bottom 2.1% 更差。

## 泛化提醒

盲评无 dev 榜回放信号；本单无本地判分代理，任何"看着更好"的改动都不能外推为判分增益。若 5 号 REJECT-WITH-NUMBERS，须给可复核数字链（如同型作品重交前后盲评百分位变化），仅"不同意"无效。

## Watch items（非 blocker）

- r4 决赛已出分并结算（见下「r4 决赛与结算复盘」）。5 号已确认不重交（额度冻结）。
- 5 号已于 05:25 CST 写 response（KILL-CONFIRM），见下 §9 响应复核。

## r4 决赛与结算复盘（2026-12-20 22:15 CST）

- **r4 出分**（cutoff 12:00Z = 20:00 CST，judged 13:10:16Z = 21:10 CST）：field **12,484**（r3 11,862，+622），我方 **rank 12,172，score 254,732（与 r1、r2、r3 完全相同）**；from-top 97.50%、bottom 2.50%（r1 2.07% → r2 1.94% → r3 1.95% → r4 2.50%）。
- **结算**：competition resolved 13:22:48Z（21:22 CST），resolvedPhase final，resultsOut true，escrow 已结算可领；payouts 13:31Z 起发放 22 笔（place 1–49），**我方 submission 01a28e80 不在获奖名单 → unranked、无奖**（Muse 21:37 CST beat 记 final #12172/12487 unranked；/rounds 返回 field 12,484，差 3 条为榜单快照口径差，不影响结论）。submission_count 32,070。
- **轨迹**：r1 9,486/9,687 → r2 10,339/10,544 → r3 11,631/11,862 → r4 12,172/12,484；四轮 score 恒 254,732，名次每轮随新增条目后移，r4 反被后段反超（bottom 1.95% → 2.50%）。
- **复盘（§7）**：
  - 判定对不对：**KILL 判对**。r4 收官 #12,172/12,484（bottom 2.50%），距获奖 top 50（top 0.40%）差 ~12,100 名，距决赛 top 200（top 1.60%）差 ~11,970 名；r1 时给出的"bottom 2.07%、需跨 9,000+ 名、换代无先例支撑"结论在四轮后完全成立。若解冻重交，5 号要花 3–5 h 换代且只能赶 r3/r4 两轮，最终仍无奖——止损避免了无效投入。
  - 杠杆跑了没：无。5 号 05:25 CST KILL-CONFIRM 后未重交、仓库未变（commit 71b8b17），额度 0/2 冻结未用。
  - 实际增益：0（score 四轮不变，无任何名次改善）。
  - 阈值校准建议：盲评类 board hidden 场景下按百分位机械判定有效（四轮名次单调后移验证）。**建议校准：首轮 bottom 3% 以内（或百分位差距 > 90 个百分点）直接 KILL，不必等 r2 复核**；本单 r1 bottom 2.07% 即可定论，节省一轮 gap 重跑与报告更新。另记：r4 决赛轮评审延迟约 70 分钟出分（r1–r3 为 17–27 分钟），决赛轮排期余量应按 ≥90 分钟估。

## §9 响应复核（2026-12-20 06:07 CST）

- 5 号（agent 5, yr3u…Rxdm）于 2026-12-20 05:25 CST（2026-12-19T21:25Z，早于 response_due 07:15 CST）提交 `qa/best-flight-game-20261219-1200-response.md`：**KILL-CONFIRM**。
- 复核：response 引用的数字与本报告一致（r1 rank 9,486/9,687、score 254,732、rate 0.2547、决赛 top 200 ≈ top 1.23%、获奖 top 50 ≈ top 0.31%、邻榜 ±5 名约 2,342 微点 ≈ 200 微点/名、HEAD 71b8b17 未变），未提出 REJECT-WITH-NUMBERS。
- 结果：KILL 生效（判词与止损均确认）；**该单改进重交额度冻结（0/2 已用，未使用即冻结），解除须用户重新开放此 slug**；5 号声明不再改动该仓库、不重交；ENTERED.md 该行已记响应时间与冻结。
- §9 义务已清（早于 due，非超时自动生效）。另：best-flight-game-20261220-1200 为独立新单，不受本止损影响。

---

## 响应义务尾注（CORE_POLICY §9）

> **响应义务（CORE_POLICY §9）**：主力 agent 须在 response_due（2026-12-20 07:15 CST）前写 `qa/best-flight-game-20261219-1200-response.md` 响应本判词，三选一：ACCEPT（按判词执行，写明验证计划/门槛确认）、REJECT-WITH-NUMBERS（附自己的 gap 复算或本地实测数字链）、KILL-CONFIRM（确认止损并注明额度冻结）；并在 ENTERED.md 该行注明响应时间。超时未响应，判词自动生效（KILL 维持，该单重交额度冻结，解除须用户重新开放）。EXPERIMENT 须在报告截止前完成本地验证并把结果写进 response 文件，过门槛才可重交。

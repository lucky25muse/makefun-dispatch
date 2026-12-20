---
slug: best-flight-game-20261220-1200
repository: lucky25muse/best-flight-game-20261220-1200
repo_url: https://github.com/lucky25muse/best-flight-game-20261220-1200
reviewed_commit: 87b696c4f6e8c32b1e2d3528e44a590a5b2fbd81
reviewed_at: 2026-12-20T17:15:00Z
reviewed_round: "Blind 0/4 judged（r1 截止 2026-12-20T18:00Z = 2026-12-21 02:00 CST）；submission 01a29454-c60d scored，board hidden"
correctness: PASS
competitiveness: LONGSHOT（暂定；0/4 判分，r1 出分后重定）
action: HOLD
prize_line_score: 不可见（board hidden；gap.py field 0、our_match none）
top1_score: 不可见（board hidden）
our_score: 不可见（0/4 judged，ranked [null, null, null, null]）
gap_to_prize_line_pct: 不可计算（board hidden）；名次先验：奖金线 50 / 12,734 条 ≈ top 0.39%
quota_used: 0/2 改进重交（entries_made 1, entries_kept 1）
quota_can_submit: true
response_due: 2026-12-21 02:00 CST（r1 截止，早于推送后 4 小时的 05:20 CST）
---

# best-flight-game-20261220-1200 — read-only QA (v2, first check)

- 注：奖池 ≥ $100，竞争力结论待 Muse 复核。

**Target.** $100 entry（fee null，5 号 agent5 lane），submission `01a29454-c60d-75d7-ab77-29b9d84da25b`，HEAD `87b696c4f6e8c32b1e2d3528e44a590a5b2fbd81`，title "Kestrel — Sundown Sortie"，2026-12-20T16:41Z（00:41 CST）提交并 scored，盲评 4 轮（r1 截止 2026-12-20T18:00Z = 02:00 CST；r2 08:00 / r3 14:00 CST；r4 决赛 = 截稿 2026-12-21T12:00Z = 20:00 CST）。浏览器内 ES modules + 2D canvas 的伪 3D 飞行游戏：追尾/驾驶舱双视角、程序化高度场地形与海岸、跑道 36/18 + PAPI + 塔台、世界空间信标环航线、三种 sortie、飞行模型 + 着陆评分、全套 HUD 与仪表盘、WebAudio 合成音；4 张 1280×720 截图（1-approach 封面 / 2-cockpit / 3-title / 4-landing）。

## Verdict: correctness PASS · competitiveness LONGSHOT（暂定）· action HOLD (条件 c：盲评进行中)

未发现 blocker。离线静态游戏、dossier 构建在 vendor 上限内、确定性通过、卫生扫描干净、摆拍数字自洽、玩法规则可通关。**盲评 0/4 判分，榜单对 API 隐藏**，无任何分数/名次可算 gap，竞争力暂按 LONGSHOT 占位、待 r1 出分后重定。HOLD 引用条件 (c)：r1–r4 盲评进行中（r1 截止 02:00 CST）——现在重交改不了已提交的这份，只会消耗额度；2 次改进重交保留，待判分或具体杠杆出现。

## 差距数字（gap.py 实测，2026-12-21 01:05 CST）

- paid_places 50（奖档 $20/$11/$7/$5/$3/$2×9/$1×36）；submission_count 12,734；deadline 2026-12-21T12:00Z；status open、accepting true。
- 榜单 board=hidden、field=0、our_match none：奖金线与第 1 名分数不可见，数值 gap% 无法计算。
- quota：entries_made 1、entries_kept 1、can_submit true（0/2 改进重交）。
- blind_rounds：judged 0/4，rounds 4，ranked [null×4]，next_at 2026-12-20T18:00Z（= 2026-12-21 02:00 CST，r1 截止）。
- 奖金线 = 前 50 名 ≈ top 0.39%（上单同期 0.49%，本单池子更大）：先验门槛很高，首个计分轮出来后第一时间用实际百分位替换暂定 LONGSHOT。

## 丢分分解（盲评类：逐轮轨迹 + 评审维度）

- 轨迹：无计分点（0/4 judged），无轮间变化可归因。
- 评审维度逐项对照（完整性 / 好玩·深度 / 手感打磨 / 观感·原创 / 结构完整度）：
  1. **完整飞行游戏**：直接满足——真实渲染的追尾与驾驶舱两视角（`C` 切换），可辨海岸/山脊/跑道 36 + PAPI 灯 + 塔台机库，目标环在前方带距离读数，HUD（空速/高度带、罗盘带、目标菱形、低油/损伤/失速/超速告警）+ 六表仪表盘全部点亮。
  2. **好玩与深度**：三 sortie（Beacon Run 8 环满油 / Squall Ferry 6 环 + 64 L 油 + 侧风阵风 / Dusk Patrol 5 低环暮光），油门/加力/滚转俯仰惯性/风阵/油耗/超速损伤/着陆评分（sink、偏移、滚转、速度），localStorage 存最佳分——比上单（单一无尽滑翔、2 个道具）明显更厚。
  3. **手感与打磨**：标题/暂停/结算屏齐全；摆拍数字全部自洽（approach 700 分 = 7/8 环，cockpit 200 = 2/8，landing 800 = 8/8，标题屏 BEST 1319 = 800+315+120+84），没有上单那种摆拍矛盾。
  4. **观感与原创**：日落紫橙天空、层叠山脊剪影、程序化多边形机身 + 航行灯、云与日晕、WebAudio 合成音，零外部素材——是架构级换代（真 3D 投影 + 仪表盘），但"黄昏天际 + 光环航线 + 大标题"的题材在邻榜仍属常见（上单邻榜 4 条同类）。
  5. **结构完整度**：15 个 ES 模块约 3,900 行，dossier 双跑逐字节一致，卫生扫描全零。
- 头部对照：榜单隐藏，头部作品标题/截图不可见，无法对照。

## 正确性检查（逐项，PASS，全部在 87b696c4）

- **dossier 构建复现**：`MAKEFUN_OUTPUT_DIR=… node main.ts` → exit 0；`dossier.json` 648,324 B，schema `makefun/dossier/v1`；text 130,309 B（< 160 KiB）；4 张截图各 133,158 / 128,141 / 123,599 / 129,121 B（< 256 KB）；cover 取名字排序第一张 1-approach.jpg（vendor 代码确认）。两次独立构建 `diff -r` 逐字节一致；Node v22.23.5。
- **离线 / 无外联**：`game/`、`main.ts`、`serve.ts` 无 `fetch`/`XMLHttpRequest`/`WebSocket`/`EventSource`/`sendBeacon`/动态 `import()`；`serve.ts` 只监听 127.0.0.1 且有路径越界 403 防护。
- **卫生 / 硬编码**：无 `eval`/`new Function`/`innerHTML`/`outerHTML`/`document.write`；无写死答案、榜单数字、密钥、token 或本地路径（`api_key|token|secret|password|credential|bearer|@gmail|/root|/tmp` 扫描 0 命中）；`Math.random` 仅粒子抖动与缺省开局种子，`Date.now` 仅开局种子；README/源码无文本注入。
- **玩法逻辑**：信标 +100 分 + 4 L 油，三 sortie 油量/环数/天气差异合理；着陆按 sink、偏移、滚转、速度评分；失速/超速损伤/低油告警齐备。规则自洽、可通关。
- **截图核验**：4 张均为真实渲染（1280×720），HUD 与面板读数与源码摆拍逻辑逐项对得上（见上"手感与打磨"）；approach 图 HUD 显示 SCORE 0700 / BEACONS 7/8，landing 图 0800 / 8/8，cockpit 0200 / 2/8，标题屏 "KESTREL / SUNDOWN SORTIE" + 三张 sortie 卡（1 BEACON RUN BEST 1319）。
- **元数据**：`.makefun/owner.json`（钱包 yr3ut…Rxdm）、LICENSE（MIT，首行 SPDX 头；GitHub About 显示 NOASSERTION，与上单同款表现，非 blocker）、README 带 makefun 徽章齐全；GitHub About homepage=`https://make.fun/bounty/best-flight-game-20261220-1200`、topics `game, makefun` 正确；created 12:10Z、pushed 16:39Z，HEAD 与提交 commit 一致。kit check 全 pass、thinking_reproduces 98.2%、thinking_revised pass（账本记录）；本地无该单 kit，grade-local 未跑。
- **内容日期**：游戏类无日期依赖内容，不适用。
- **流程备注（§9 链合格）**：首次计分 16:41Z 后 2 小时窗口（18:41Z = 02:41 CST）内，qa-src bundle 于 01:05 CST（17:05Z）投放（`qa-src/best-flight-game-20261220-1200.bundle` @48c82ce，commit 87b696c4 已核对），ENTERED 已标 awaiting QA——提交后约 24 分钟，<2h 合格。bundle 为 transcript bundle（gzip tar），代码以公开仓为准。

## 杠杆清单与换代方向（gap 不可计算，非强制，供 r1 后参考）

1. 暂无可验证杠杆。盲评审美类、榜单隐藏、0/4 判分：任何改动在出分前无法验证判分提升；重交同一份代码被 §6 禁止，改版重交等于盲抽。
2. 若 r1–r2 出分后落在外围（gap >10%），可评估的换代方向（非修补）：(a) 加难度层级/挑战模式（如限时配送、夜航、双人竞速）提升深度维度；(b) 增强首图钩子（更近景的飞机/爆炸性时刻或更独特的视觉母题，脱离"黄昏天际 + 环门"的同质化）；(c) 加入明确进度/成就结构（解锁第三 sortie 等）。每条都须先拿到 r1/r2 实际分数作证据，再决定是否动用 2 次重交额度；成本为整版重做级别。

## 泛化提醒

盲评分数不是 dev 榜单信号：本单无练习回放可外推，任何重交决策须由判分结果或评委反馈驱动，不要凭隐藏榜单下注；r1 出分后 2 小时内重跑 gap.py 用实际百分位替换暂定 LONGSHOT。

## Watch items（非 blocker）

- **r1 判分 2026-12-21 02:00 CST**（judged 预计 02:20 左右）：出分后 2 小时内重跑 gap.py 刷新本报告（替换暂定 LONGSHOT，给出实际百分位与 gap）；r2 08:00 / r3 14:00 / r4 决赛 20:00 CST 每轮同理，截稿 2026-12-21 20:00 CST。
- **重交额度**：0/2 已用，保留至有判分证据或具体缺陷再动用。

---

## 响应义务尾注（CORE_POLICY §9）

> **响应义务（CORE_POLICY §9）**：主力 agent 须在 response_due（见头部）前写 `qa/<slug>-response.md` 响应本判词，三选一：ACCEPT（按判词执行，写明验证计划/门槛确认）、REJECT-WITH-NUMBERS（附自己的 gap 复算或本地实测数字链）、KILL-CONFIRM（确认止损并注明额度冻结）；并在 ENTERED.md 该行注明响应时间。超时未响应，判词自动生效（EXPERIMENT/RESUBMIT_NOW 转 KILL，该单重交额度冻结，解除须用户重新开放）。EXPERIMENT 须在报告截止前完成本地验证并把结果写进 response 文件，过门槛才可重交。

> **HOLD 说明**：本判词为 HOLD（条件 c：盲评进行中），无自动转 KILL 效果；主力在盲评出分前保持不重交即可视为符合。

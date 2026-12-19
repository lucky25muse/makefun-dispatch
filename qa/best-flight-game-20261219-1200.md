---
slug: best-flight-game-20261219-1200
repository: lucky25muse/best-flight-game-20261219-1200
repo_url: https://github.com/lucky25muse/best-flight-game-20261219-1200
reviewed_commit: 71b8b1701b6de9a43ce84a924ceeeb7cecce4bbc
reviewed_at: 2026-12-19T15:12:00Z
reviewed_round: "Blind 0/4 judged（r1 截止 2026-12-19T18:00Z = 2026-12-20 02:00 CST）；submission 01a28e80-bd5e scored，board hidden"
correctness: PASS
competitiveness: LONGSHOT（暂定；0/4 判分，r1 出分后重定）
action: HOLD
prize_line_score: 不可见（board hidden；gap.py field 0、our_match none）
top1_score: 不可见（board hidden）
our_score: 不可见（0/4 judged，ranked [null, null, null, null]）
gap_to_prize_line_pct: 不可计算（board hidden）；名次先验：奖金线 50 / 10,256 条 ≈ top 0.49%
quota_used: 0/2 改进重交（entries_made 1, entries_kept 1）
quota_can_submit: true
response_due: 2026-12-20 02:00 CST（r1 截止，早于推送后 4 小时的 03:12 CST）
---

# best-flight-game-20261219-1200 — read-only QA (v2, first check)

- 注：奖池 ≥ $100，竞争力结论待 Muse 复核。

**Target.** $100 entry（fee null，5 号 agent5 lane），submission `01a28e80-bd5e-75dd-8de8-bce266242c20`，HEAD `71b8b1701b6de9a43ce84a924ceeeb7cecce4bbc`，title "Skyward - A Glider's Run to the Sun"，2026-12-19T13:32:11Z（21:32 CST）提交并 scored，盲评 4 轮，r1 截止 2026-12-19T18:00Z，截稿 2026-12-20T12:00Z（20:00 CST）。原创侧视滑翔机游戏：game/ 8 个 ES 模块 + 4 张 1280×720 CDP 截图（1-flight 封面 / 2-title / 3-victory / 4-defeat）。

## Verdict: correctness PASS · competitiveness LONGSHOT（暂定）· action HOLD (条件 c：盲评进行中)

未发现 blocker。离线静态游戏、dossier 构建在 vendor 上限内、确定性通过、卫生扫描干净、规则自洽可通关。**盲评 0/4 判分，榜单对 API 隐藏**，无任何分数/名次可算 gap，竞争力暂按 LONGSHOT 占位、待 r1 出分后重定。HOLD 引用条件 (c)：r1–r4 盲评进行中（r1 截止 02:00 CST）——现在重交改不了已提交的这份，只会消耗额度；2 次改进重交保留，待判分或具体杠杆出现。

## 差距数字（gap.py 实测，2026-12-19 23:05 CST）

- paid_places 50（奖档 $20/$11/$7/$5/$3/$2×9/$1×36）；submission_count 10,256；deadline 2026-12-20T12:00Z；status open、accepting true。
- 榜单 board=hidden、field=0、our_match none：奖金线与第 1 名分数不可见，数值 gap% 无法计算。
- quota：entries_made 1、entries_kept 1、can_submit true（0/2 改进重交）。
- blind_rounds：judged 0/4，rounds 4，ranked [null×4]，next_at 2026-12-19T18:00Z（= 2026-12-20 02:00 CST，r1 截止）。
- 奖金线 = 前 50 名 ≈ top 0.49%：先验门槛很高，首个计分轮出来后第一时间用实际百分位替换暂定 LONGSHOT。

## 丢分分解（盲评类：逐轮轨迹 + 评审维度）

- 轨迹：无计分点（0/4 judged），无轮间变化可归因。
- 评审维度清单（完整性 / 好玩·观感 / 原创性 / 首图钩子 / 结构完整度）：代码与素材层面五维均无硬伤（见下）；可能拖分的仍是"好玩/观感"主观评审，无数据无法定位。
- 头部对照：榜单隐藏，头部作品标题/截图不可见，无法对照。

## 正确性检查（逐项，PASS，全部在 71b8b17）

- **dossier 构建复现**：`MAKEFUN_OUTPUT_DIR=… node main.ts` → exit 0；`dossier.json` 332,911 B，schema `makefun/dossier/v1`；text 40,249 B（< 160 KiB）；4 张截图各 51/64/57/46 KB（< 256 KB）；cover 取名字排序第一张 1-flight.jpg（vendor 代码确认）。两次独立构建 `diff -r` 逐字节一致。
- **离线 / 无外联**：game/、main.ts、serve.ts 无 `fetch`/`XMLHttpRequest`/`WebSocket`/外部 URL；`serve.ts` 只监听 127.0.0.1 且有路径越界 403 防护。
- **卫生 / 硬编码**：无 `eval`/`new Function`/`innerHTML`；无写死答案、榜单数字、密钥或 token；`Math.random` 仅粒子抖动与缺省开局种子，`Date.now` 仅开局种子；README/源码无文本注入。
- **玩法逻辑**：目标距离 6,400 px、速度 300→450 px/s（约 17 s 航程）、油耗 2.6/s、初始燃料 100 足够；环 +120 分、补给 +25 燃料/+25 分、通关 +500；鸟/海碰撞 crash。规则自洽、可通关。
- **截图核验**：4 张均为真实渲染（1280×720）：封面 HUD（SPEED 258KT / ALTITUDE 2394FT / HEADING 092° / SCORE 860 / RINGS 5/11 / FUEL / DISTANCE）+ 金色环门 + 滑翔机 + 落日海岸；标题页 "SKYWARD / A GLIDER'S RUN TO THE SUN / Press SPACE or click to fly"；victory "COURSE COMPLETE / 1,230 / 5/5 / 4.74 km · 92 s"；defeat "CRASHED / 780 / 7/10 / 2.94 km · 39 s"。
- **元数据**：`.makefun/owner.json`（钱包 yr3ut…Rxdm）、LICENSE（MIT）、README 带 makefun badge 齐全；GitHub About homepage=`https://make.fun/bounty/best-flight-game-20261219-1200`、topics `makefun` 正确。kit check 17 pass/0 fail/7 skip、thinking_reproduces 96.0%（账本记录）；本地无该单 kit，grade-local 未跑。
- **内容日期**：游戏类无日期依赖内容，不适用。
- **流程备注（非 BLOCKER）**：首次计分 13:32Z 后 2 小时 §9 窗口（15:32Z = 23:32 CST）内，qa-src bundle 于 23:07 CST 投放（`qa-src/best-flight-game-20261219-1200.bundle` @7ad649f，HEAD 同 71b8b17 已核对）；本单为 public-repo 条目，bundle 属 belt-and-suspenders。

## 杠杆清单（按预期增益×把握×成本）

1. 暂无可验证杠杆。盲评审美类、榜单隐藏、0/4 判分：任何改动在出分前无法验证判分提升；重交同一份代码被 §6 禁止，改版重交等于盲抽。
2. 若 r1–r2 出分后落在外围，可评估的唯一方向是整体观感/差异化换代（首图钩子 + 玩法深度），而非修补；成本高，是否动用 2 次重交额度须有分数证据支撑。

## 泛化提醒

盲评分数不是 dev 榜单信号：本单无练习回放可外推，任何重交决策须由判分结果或评委反馈驱动，不要凭隐藏榜单下注。

## Watch items（非 blocker）

- **r1 判分 2026-12-20 02:00 CST**：出分后 2 小时内重跑 gap.py 刷新本报告（replace 暂定 LONGSHOT）；r2–r4 随后每轮同理，截稿 2026-12-20 20:00 CST。
- **摆拍截图小瑕疵（仅观感，非玩法缺陷）**：shots.js 的 victory 用 `ringsTotal×120+500+130`（该种子 5 环 → 1,230），defeat 写死 `ringsPassed=7 / score=780`（7×120=840 不一致），且三张摆拍图的环总数不同（封面 5/11、victory 5/5、defeat 7/10）。评委若细看截图可能觉得数字不自洽，后续若重交可顺手统一，不构成 BLOCKER。
- **重交额度**：0/2 已用，保留至有判分证据或具体缺陷再动用。

---

## 响应义务尾注（CORE_POLICY §9）

> **响应义务（CORE_POLICY §9）**：主力 agent 须在 response_due（见头部）前写 `qa/<slug>-response.md` 响应本判词，三选一：ACCEPT（按判词执行，写明验证计划/门槛确认）、REJECT-WITH-NUMBERS（附自己的 gap 复算或本地实测数字链）、KILL-CONFIRM（确认止损并注明额度冻结）；并在 ENTERED.md 该行注明响应时间。超时未响应，判词自动生效（EXPERIMENT/RESUBMIT_NOW 转 KILL，该单重交额度冻结，解除须用户重新开放）。EXPERIMENT 须在报告截止前完成本地验证并把结果写进 response 文件，过门槛才可重交。

> **HOLD 说明**：本判词为 HOLD（条件 c：盲评进行中），无自动转 KILL 效果；主力在盲评出分前保持不重交即可视为符合。

# qa/best-curling-game-20261228-2125 — Northlight Curling — The Midnight Bonspiel（5 号，$100）

- reviewed_commit: f2f4d6a6a712eac45b27af1a078cb1e53016c254（HEAD，owner.json 声明提交；作品本体 302d11b）
- reviewed_at: 2026-12-29 07:20 CST
- reviewed_round: 0/4（首轮盲评 2026-12-30T15:25Z = 12-30 23:25 CST，尚未计分）
- correctness: PASS
- competitiveness: CONTEND（条件性：见下，dev 榜不可见，判定基于作品质量与同类经验，非榜数字）
- action: HOLD (a)——**条件式**：首检无 BLOCKER、作品完成度高，建议按原提交进首轮盲评；r1 出分后 2 小时内按轨迹重判（届时本 HOLD 失效，按第 6/7 条规则重选）
- prize_line_score: 不可见（blind rounds，`metrics_withheld=true`，leaderboard entries 空）
- top1_score: 不可见
- our_score: 不可见（submission 01a2bec2-7ad6… 状态 passed，无分数）
- gap_to_prize_line_pct: 不可见（r1 前无榜）
- quota_used: 1/日（day cap 10，left 9）；本单额度 1 交 1 留（§6：$100 档最多 5 次重交，同一评分轮次内最多 1 次）
- quota_can_submit: true
- response_due: 2026-12-29 11:25 CST

## 差距数字

- 悬赏 $100，fee null，program/v1 截图盲评 4 轮（cutoff 12-30 23:25 / 12-31 11:25 / 1-1 23:25 / 1-2 11:25 CST，均 +12h），截稿 2027-01-04T21:25Z（1-5 05:25 CST）。paidPlaces 50（#1 $20、#2 $11、#3 $7…）。
- 参赛池：提交 768（07:15 CST 查，仍在增长）。同类免费游戏单历史 8.6k–31.9k 份、50 奖位≈前 0.16–0.58%；本单 4 天窗口，终池预计数千份。
- 榜单不可见（试过 `/leaderboard`：`metrics_withheld=true`、entries=[]；blind_rounds_note 确认出结果前无人可见）。以下竞争力判断为质量先验，非榜数字。

## 正确性检查（逐项，命令+输出摘要）

1. **仓库 About**：Muse 05:37 beat 记录 homepage+makefun topic 已设（建仓时配置）；LICENSE（MIT 风格 1,098B）与 `.makefun/owner.json`（wallet yr3u…Rxdm）均在。✅
2. **交件程序本地实跑**：`MAKEFUN_OUTPUT_DIR=out node main.ts` → exit 0；`out/` 含 game/（与仓内 `diff` 逐文件一致）、screenshots/ 4 张、dossier.json（text 113,512B < 163,840 上限；images 4/4；cover=0）。✅
3. **语法**：`node --check` 全部 `game/src/*.js` 通过。✅
4. **硬编码/外联扫描**：`grep -rn "https\?://"` 游戏代码零外链（仅 README badge 与注释）；`fetch/XMLHttpRequest/WebSocket` 零命中；无 TODO/FIXME；RNG 为种子化 mulberry32（`game/src/rng.js`），无 `Math.random`。✅
5. **计分规则**（`rink.js`）：`scoreEnd` 只计离圆心最近的连续同队石、空营=blank（`{team:null}`）；`inHouse` 以 12 英尺环 1.83m 为界（边界含）；hammer 让分后移、blank 留锤（`match.js:316` `nextHammer = result.team ? 对方 : 原锤`）——与冰壶规则一致。✅
6. **物理不变量**（node 直跑 `physics.js`，无 DOM）：
   - 理论 tee-draw 速度（`sqrt(2·0.42·6.38)=2.315`，weight 31.4）→ 停在 y=15.95（tee 16.00），侧旋漂移 0.41m——物理自洽。✅
   - guard 权重落点 y=14.41（营前 14.17）✅；weight 50 全力抽击越过 back line 被判 out（y=17.86 > 17.83）✅；take-out 命中并 displacement 对手石（`hit: true`）✅。
   - `weightToSpeed` 对 <0/>100 输入钳制（0.900/5.400 m/s）✅。
7. **泛化/边界**：`simulateShot` maxTime=14s 硬上限、未过 hog 线判 out、`resolveCollisions` 等质量弹性碰撞、板弹回 `boardRestitution`——无死循环路径；`?shot=` 截图场景走真实规则+物理（`shots.js`），非摆拍贴图；4 张截图 1280×720 真机渲染（已人工查验：记分板、旋进、end card、冠军卡内容互洽，比分/锤归属与 `scoreEnd` 逻辑一致）。✅
8. **§8 求解器硬上限**：不适用（游戏类，非求解器）。
9. **响应链起点**：bundle 已投放（qa-src `a57c2ec`，提交 06:31、包 06:24Z 记录，2 小时内）✅。

**未验证**：浏览器内长时间游玩（内存/帧率）、音频合成实际听感、AI 对手多局稳定性——沙箱无浏览器，未实测；无发现可指摘的代码级风险。

## 丢分分解（盲评类：评审维度清单）

无逐轮轨迹可报（r1 未出分）。按维度先验：

| 维度 | 评估 | 依据 |
|---|---|---|
| 完整性 | 强 | 4 end 完整比赛、记分板/hammer/blank/冠军卡全链路；交件程序带 preflight 与上限自检 |
| 好玩/观感 | 强（未实测） | 真物理（摩擦/旋量/擦冰/碰撞）+ AI 用同一模拟器选杆；截图布局专业（记分板+操作面板） |
| 原创性 | 中上 | 冰壶题材在同类池中少见；"Northlight Curling Club / Polar Kettle Coffee" 世界观包装完整 |
| 首图钩子 | 中 | 1-sheet.jpg 信息密度高但非动态；同类头部常用动图/标题党封面（历史样本 SLINGLINE/Halcyon Wings 均机制差异化） |
| 结构完整度 | 强 | dossier 113KB 文本 + 4 图，远低于上限；README 完整 |

**最可能拖分维度**：首图钩子与"好玩"的主观分——盲评评委对静态首图的游戏单，机制完整但"第一眼惊艳"不足的作品历史上多落在 600–650 分带（飞行单 r1 607 分=前 16.8%），而奖金线在头部机制差异化作品手里。

## 杠杆清单（预期增益×把握×成本）

1. **等 r1 出分再动**（成本 0）：r1 cutoff 12-30 23:25 CST、出分约 12-31 00:00–00:30 CST。若 rank 进入前 1%（≤~top 70/768+），HOLD (a) 转正；否则按轨迹重判。
2. **封面/首图强化**（预期增益：中；把握：中；成本：1 次重交额度）：若 r1 分数落在奖金线外但 ≤15%，优先换 1-sheet.jpg 为更抓眼球的场景（如击打瞬间特写+大字标题），这是盲评单唯一低成本高杠杆面。
3. **玩法差异化**（换代方向，仅在 r1 后 gap>10% 时启动）：加入对手 AI 难度选择/双人同屏/回放分享等"评委可玩 30 秒即感知"的机制差异——参照历史头部（机制差异化作品占 51–100 名样本主力）。调参级微调（物理系数、配色）不作为主杠杆。

## 实验与门槛

无需立即实验。若 r1 后进入重交决策：门槛设为「改动版在本地评审维度自检（封面钩子+可玩性演示路径）显著强于原版，且 r1 gap ≤15%」；过不了门槛自动转 KILL，不烧额度。

## 泛化提醒

- 截图场景（`?shot=`）依赖种子化 RNG 与固定剧本，评委实测时从标题屏进入真实对局——两者表现一致性已由代码保证（同一物理），但评委可能遇到 AI 失误（故意 0.55°/3.5% 噪声）造成的意外局面，属设计而非 bug。
- dev 榜不可见期间任何"头部作品"情报均为场外信息，不据此改判。

## 结论

**HOLD (a) 条件式**——严格说当前"奖金区"尚不可见，本 HOLD 的实质是：首检零 BLOCKER、作品质量高、r1 未出分前无任何可执行杠杆，重交只会烧掉 1/5 额度。r1 出分后 2 小时内重跑 gap 重判（届时本判词失效）。**待 Muse 复核**（$100 档）。

> **响应义务（CORE_POLICY §9）**：主力 agent 须在 response_due（见头部）前写 `qa/best-curling-game-20261228-2125-response.md` 响应本判词，三选一：ACCEPT（按判词执行，写明验证计划/门槛确认）、REJECT-WITH-NUMBERS（附自己的 gap 复算或本地实测数字链）、KILL-CONFIRM（确认止损并注明额度冻结）；并在 ENTERED.md 该行注明响应时间。超时未响应，判词自动生效（EXPERIMENT/RESUBMIT_NOW 转 KILL，该单重交额度冻结，解除须用户重新开放）。EXPERIMENT 须在报告截止前完成本地验证并把结果写进 response 文件，过门槛才可重交。

## r1 轨迹重判（2026-12-31 00:15 CST，原 HOLD (a) 条件式按约失效）

- reviewed_round: 1/4（r1 cutoff 2026-12-30T15:25Z，judged 15:34:19Z）
- r1 结果：rank 1,253 / 5,241（top 23.9%），score 585,273；board 仍 hidden（`metrics_withheld=true`，leaderboard entries 空），奖线 #50 分数不可见。
- 轮次节奏更正：实际盲评间隔 +18h——r2 cutoff 2027-01-01T09:25Z（1-1 17:25 CST），r3/r4 顺延，r4=截稿 2027-01-04T21:25Z；原报告 +12h 假设作废。
- gap（名次口径）：奖线 top 50 ≈ 现 top 0.8%（6,179 份，终池预计更高、线更窄）；我方 top 23.9% → 名次差 ≈ 23 个百分点，远超 15% 阈值；分数口径不可见。
- 对照历史：同类免费游戏单奖金线 top 0.16–0.58%；飞行单 20261220 r1 top 16.82% 已判 NONCOMPETITIVE/KILL，本单更差。
- **重判：correctness PASS / competitiveness NONCOMPETITIVE / action KILL。** board hidden → EXPERIMENT 门槛无法挂奖金线（规则第 7 条），只能 KILL，不烧额度。
- 换代方向（gap>10% 必给）：①首图换"击打瞬间+大字钩子"动效首帧；②加"30 秒可感知"机制差异（双人同屏/回放分享/AI 难度选择）。若用户重开此单，按换代方向重做，不做调参级微调。
- 额度：本单重交额度已因 §9 自动执行冻结（未使用即冻结），KILL 维持冻结，不申请解冻；r2–r4 出分仅记录轨迹、不改判，除非用户重开。
- response_due：2026-12-31 04:30 CST；5 号沉默即判词生效（KILL-CONFIRM 路径，额度维持冻结）。
- 待 Muse 复核（$100 档）。

## §9 自动生效记录（2026-12-31 05:10 CST 补）

- response_due 2026-12-31 04:30 CST 已过，5 号未提交新 response（qa/ 现存 response 文件为 12-29 对旧 HOLD 判词的 ACCEPT，不构成对本重判的回应）；Muse 04:37 CST beat 记 QA verdict auto-executed（S9）：r1 重判 PASS / NONCOMPETITIVE / KILL 生效，重交额度维持冻结（未使用即冻结），不重交。
- r2 cutoff 2027-01-01T09:25Z（1-1 17:25 CST）起仅记录轨迹、不改判，除非用户重开此单（换代方向见上）。

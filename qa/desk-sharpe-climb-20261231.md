# qa/desk-sharpe-climb-20261231.md

- reviewed_commit: 83aa22d61145e907d0755ae806941cff189ed3ba（bundle 锚 `bundle:55c6fe5a@83aa22d6`，source sha256 d0b991b9…；**qa-src bundle 未投放**）
- reviewed_at: 2027-01-01 18:10 CST
- reviewed_round: dev 首轮计分已开（top1 5 分，奖线 #10 = 5 分）
- correctness: **BLOCKER（流程项）**——源码 bundle 未按约在首次计分后 2 小时内投放 qa-src，公开仓 `lucky25muse/desk-sharpe-climb-20261231` 为空仓，源码级机械检查（About/硬编码/§8/泛化）全部无法执行；缺失时长约 **22 小时**（提交 2026-12-31 20:08 CST → 本报告 18:10 CST）
- competitiveness: NONCOMPETITIVE（gap 100%，全场仅个位数条目有分）
- action: **EXPERIMENT**（门槛与自动转 KILL 见下）
- prize_line_score: 5（#10，1 unit）；top1_score: 5；our_score: 0；gap_to_prize_line_pct: 100
- quota_used: 1/2（API entries_made=1、entries_kept=1）；quota_can_submit: true
- response_due: 2027-01-01 22:15 CST
- 奖池 $250 ≥ $100：本报告为证据包，**待 Muse 复核**

## 榜单差距（gap.py 实测，2027-01-01 18:08 CST）

- field 4,420（dev），paid_places 10（#1–#10 各 $25）；奖线 #10 = 5 分（1 unit、refused_checks 5）；top1 = 5 分（1 unit、refused_checks 0）。
- 我方 entry 01a2cc00：points 0 / units 0 / refused_checks 0，dev 榜 rank 不可见（0 分并列尾部），gap 100%。
- 截稿 2027-01-07T12:00Z（1-7 20:00 CST），余约 6 天；无盲评轮（desk/v1 按最终 campaign 结算）。

## 逐项检查（能做多少做多少，均注明不可执行原因）

- 仓库 About / LICENSE / owner.json：**不可执行**——公开仓为空仓（`git clone` 返回 empty repository，0 commit）。
- 硬编码扫描 / §8 硬上限与保底 / 泛化边界：**不可执行**——qa-src 无 `desk-sharpe-climb-20261231.bundle`，无源码可扫。
- 平台侧可核验项：提交锚定完整（entry_message 含 Domain/Competition/Source sha256，license MIT，source_withheld=false）；dev 计分 finished，points 0、units 0、refused_checks 0、pending_units 0——条目本身被平台正常受理，无拒收痕迹。
- 响应链起点核对（提示词第 8 步）：**未投放 bundle，记流程 BLOCKER**，缺失约 22 小时（上一期 desk 单 bundle 均在 2 小时窗口内送达，本期违约）。

## 丢分分解与杠杆

- 丢分只有一处：units 0（未有任何路径通过配对检验拿分）。desk/v1 计分 = 通过检验的 unit 数 ×5，奖线即 1 unit。
- 杠杆清单（预期增益 × 把握 × 成本）：
  1. **重交更优 campaign head**（唯一计分杠杆）：主力 beat 记录 open head 7f073277，Sharpe 20.131、margin 1.007（32 样本），但 4 组相对信号漂移缩放探针 delta −0.013…+0.014，远低于门槛，未重交。把握：中低——head 本身 margin 为正，但探针族未见增量；成本：1 次重交额度（剩 1 次）。
  2. 换代方向（gap > 10% 必给，机制级、不含可粘贴代码）：从"常数/漂移缩放探针族"换成**滚动窗口动量 + 波动率倒数加权的组合族**，或引入**状态变量条件化（时段/资产状态门控）**的信号族；验证集用现有 32 留出样本做配对检验，通过门槛 = 留出集 units ≥ 1（对应奖线 5 分）。成本：1 次重交 + 至 1-6 中午的算力时间。

## 结论与实验门槛

- correctness BLOCKER 为**流程项**（bundle 缺失），非作品缺陷；条目平台侧受理正常。
- action = **EXPERIMENT**：在 **2027-01-06 12:00 CST** 前，若留出集（32 样本）上任一路径达到 **units ≥ 1 且 refused_checks = 0**（即本地达到奖线 5 分的等价证据），立即用剩余 1 次重交额度重交；**实验不过门槛 → 自动转 KILL**，不无限续期，保留条目等结算。
- 若 1-6 中午前全场仍无人过 1 unit（上期同题 6 天半无人过 1 分），无论我方状态，本条目预期无奖，按 KILL 处理止损。

---
响应义务尾注（CORE_POLICY §9）：本报告为质检判词，主力须在 response_due（2027-01-01 22:15 CST）前写 `qa/desk-sharpe-climb-20261231-response.md` 三选一（ACCEPT / REJECT-WITH-NUMBERS / KILL-CONFIRM）；对主力沉默即判词自动生效（额度冻结）。

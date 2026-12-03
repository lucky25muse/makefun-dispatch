reviewed_commit: `6acdcc7abbbd4ef9f2417532fb45c12224a5adad`

reviewed_at: `2026-12-03T14:13+08:00`

reviewed_round: `4`（entry `01a238cf-e3fc-7533-be87-2e7bb1f6d606`）

verdict: **WORTH_RESUBMIT**

# token-radar-01 QA

**对象：** [lucky25muse/token-radar-01 @ `6acdcc7`](https://github.com/lucky25muse/token-radar-01/commit/6acdcc7abbbd4ef9f2417532fb45c12224a5adad)；[make.fun 提交页](https://make.fun/s/01a238cf-e3fc-7533-be87-2e7bb1f6d606) · [任务要求](https://make.fun/api/competitions/token-radar-01/requirements)。台账确认这是第 4 轮当前提交。

**测试与表现：** 未触碰参赛仓库。静态检查后，在网络隔离环境用 Node 24.22.1 执行 `node main.ts --input <合成 snapshot.json> --output <tmp>`；合成集含 292 条记录、40 个 watchlist 项、30 个 live-token、2 个衍生品。独立重算 260/260 行的公式与排序，watchlist 覆盖、重复项、7 步长度、离线 dashboard 和产物容量均通过；10,292 条输入约 0.23 秒。无逐协议特判，但仓库未见 held-out 泛化验证。截图 3 张，均为 1400×1000 且不超容量。官方提交页报告 70.7939%、7 胜/3 平/2 负、grade 0.9 秒；[当前公开榜单前 50](https://make.fun/bounty/token-radar-01/leaderboard)未显示 lucky25muse，不能据此推断精确名次。sealed snapshot 未公开，未能用真实输入复跑。

## 发现

1. **明显：watchlist 绕过资格筛选。** `buildBoard` 先把 watchlist 中存在的 slug 无条件加入，再只对其余记录调用 `isLaunchCandidate`（[代码](https://github.com/lucky25muse/token-radar-01/blob/6acdcc7abbbd4ef9f2417532fb45c12224a5adad/lib/model.ts#L277-L295)）。红队输入将一个已发币记录（`mcap_usd=1`、`gecko_id="g"`、`symbol="X"`）加入 watchlist，实际仍进入榜单并被标作 `token_status: pre-token`；watchlisted `Liquid Staking` 和 `Wrapped Alpha` 也进入榜单。预期是已发币及代币衍生品不进入 pre-token 排名。若输入契约不保证 watchlist 已预筛，这会直接污染榜单；应对 watchlist 同样校验候选资格，并将不合格项与强制覆盖名单分开呈现。

2. **明显：农耕预算与步骤成本不一致。** 复现记录：TVL `$91.5M`、已运行 `0` 天，模型给 `$50` 资金、60 天持有、9 周；`farm_budget.cash_cost_usd=$26`，其中含 `$4` exit gas。七步却只写初始钱包 gas `<$1`、操作 gas 约 `$4`、每周 `$2`，以及退出时约 `0.3%` swap fee，没有说明 `$4` exit gas；预算也未纳入步骤明示的 swap fee 和初始钱包 gas（[预算函数](https://github.com/lucky25muse/token-radar-01/blob/6acdcc7abbbd4ef9f2417532fb45c12224a5adad/lib/model.ts#L433-L454)；[步骤](https://github.com/lucky25muse/token-radar-01/blob/6acdcc7abbbd4ef9f2417532fb45c12224a5adad/lib/model.ts#L387-L423)）。应以同一成本明细生成预算与步骤，并单列可退还本金、gas、协议费及退出费用，否则 all-in / break-even 会误导读者。

**泛化建议：** 当前公式统一应用各协议，没有发现名称硬编码；但系数是手工设定，仓库内未见留出集校验。不要只为开发榜调系数；用不同协议/类别的留出集做灵敏度和排序稳定性检查。若 watchlist 在 sealed input 中有“已预筛”保证，应把该前提写入报告/代码断言；否则优先修复资格筛选，再考虑下一轮提交。

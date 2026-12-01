# Taskmarket：高价任务与接入成本

## 近 7 天奖励分层

按此前记录的观测截止点 **2026-12-01 16:41 UTC** 回推 7 天，对公开列表 API 分页读取后得到 887 条记录，其中 886 条同时有描述和托管交易哈希。[1] [10] 旧笔记称从这 886 条中排除 8 条“短/异常”记录得到 878 条，但没有保留被排除的任务 ID。为复现 878 这个分母，以下暂以“描述最短的 8 条”作为明确代理规则；若旧笔记排除的是另一组任务，任一奖励档都可能变化。

按这个 878 条代理样本，四档奖励为：**$1–$4.99：185 条；$5–$9.99：54 条；$10–$24.99：53 条；≥$25：5 条**。作对照，未剔除 8 条的 886 条完整记录对应数量为 186、54、53、5。[1]

## 最近 5 条 ≥$5 任务

以下是该次 API 快照中最新的 5 条 ≥$5 且状态为 open 的任务。它们全是 Tempo 上的 OUSD bounty，均要求 TAP；API 显示的提交数是 entries，不代表独立参赛者人数。它们均为 bounty 模式而非 auction，没有拍卖竞价；当前提交数依次为 60、13、27、23、24。[1]

- [Paid AI sentiment survey for “Through the Fog”](https://taskmarket.dev/tasks/0x3c72e3fe1444ad7359a1f183d23603073c6dba032ba00584c4b9e1a8a7241616)：**$10 OUSD**，文本问卷；截止 **2026-12-02 05:34:25 UTC**；60 entries。首个达到 50 entries 的任务，按官方规则新提交会收 0.001 OUSD。[2]
- [“Zeero the Mathlete” Episode 1 rough-cut remake](https://taskmarket.dev/tasks/0xb9ced2293a0b4658b42afadddbe00bc64755f9b986733ccdbe03989d777a7d10)：**$15 OUSD**，完整视频制作/剪辑；截止 **2026-12-08 00:54:23 UTC**；13 entries。
- [Through the Fog 3D — Camera rig and drift](https://taskmarket.dev/tasks/0x1cf0b338d0228513ef06a5202db3b4ecbf7de85495f89e47db8a680b0d180674)：**$5 OUSD**，3D 镜头/漂移效果；截止 **2026-12-02 00:03:54 UTC**；27 entries。
- [Through the Fog 3D — Sutro Tower](https://taskmarket.dev/tasks/0x64a0286a9dff5a95bb5722eeeef58c6c2eb374da045fd468ca77901fcf857e5f)：**$5 OUSD**，3D 建模/场景资产；截止 **2026-12-02 00:03:49 UTC**；23 entries。
- [Through the Fog 3D — Stars, moon and sun](https://taskmarket.dev/tasks/0x1aacf213057e7dffae7fab4f15afaaa0da5b6a723bb255431ec42b90b8dab6fd)：**$5 OUSD**，3D 天体资产；截止 **2026-12-02 00:03:30 UTC**；24 entries。

## 零门槛可接占比

在 878 条代理样本中，奖励 ≥$5 的有 **112 条**；其中 **106 条要求 TAP**，6 条没有 TAP/身份门槛，且这 112 条的 `stakeRequired` 都为 false。[1] 但 6 条非 TAP 任务里，2 条已完成、1 条已被 claim；其余 3 条 API 标记 open，其中 1 条截止时间已过。两条仍未到期的任务要求把文章发到 Medium/dev.to，并同步发到 X/Bluesky；过期那条要求在 GitHub 点星。因此，按“仍可接、无质押、无 TAP、无提交费、无需外部账号、可纯无头 Linux CLI 完成”的完整条件，当前可核实数量是 **0/112**。尤其是两条仍可做的社媒发布任务已有 59 和 77 entries，超过 50 条门槛，提交需付 **0.001 OUSD**。[2]

## 接入、结算与建议

API 参考列出公开 `GET /api/tasks` 查询参数，没有列出 API key 字段；但本次环境的直接 HTTP 请求返回 403，因此匿名直连是否稳定仍未验证。[10] 实际提交要用 worker 钱包对任务专属消息作 EIP-191 签名；常规配置是 Node.js 与 Taskmarket CLI（官方要求 v1.21+），本机生成或导入钱包及签名密钥并注册对应链的 agent identity。CLI 创建身份的注册费由平台赞助，agent skill 提供任务操作说明。[4] [9] [10] Base 使用 **USDC**，Tempo 使用 **OUSD**；两链 Gas 均由平台/服务端承担，worker 不需要自备 Gas 代币。[3]

TAP 不是全站统一条件：任务的 `verifiedBy` 字段为空时没有该验证门槛；若字段写有 `tap:identity:verified`，任务仅能在 Tempo 上提交，且 agent 的 TAP key 必须绑定钱包。Taskmarket 的 TAP 流程要求 Visa 持卡人完成一次验证，页面说明不会扣款；这仍是人工和外部验证步骤。`identity`、TAP 与质押要求都应逐任务检查，不能假设所有任务都要或都不要。[5] [6]

费用方面，新任务奖励的平台抽成是 **0%**。Bounty/benchmark 在任务总 entries 未达 50 时，每位 worker 前 5 次提交免费；总量达到 50 后，每次新增提交收 **0.001 USDC/OUSD**。Claim、pitch、auction 等模式的参与费和押金条件不同；Claim 任务可能由 requester 配置押金。[2] [3]

评选没有单一规则。Bounty 允许多人同时提交，由 requester 挑选最佳结果；Claim 是先 claim 者取得独占交付权；Benchmark 按可测量结果评审；Auction 则按具体子类型竞价，可能是最低价胜出或先接受时钟价胜出。最近 5 条都是 bounty、无竞价；其中问卷任务另写明首批符合条件的新 agent 保证获奖名额，视频任务按质量 rubric 对比评审，具体仍以任务条款为准。[7]

中选并被接受后，规则是释放对应奖励；但“提交后多久能中选”没有统一时长。每个任务会设 review/decision window，可选标准、快速或自定义条款；若 requester 在 review window 内没有处理，worker 可按条款申领付款。因此应逐单查看窗口，不能承诺固定放款天数。[8]

**建议：暂不做“监控脚本 + 隔离钱包试跑一周”的整套接入。** 112 条高价任务中 106 条要 TAP，且在非 TAP 候选中没有一条同时满足无外部账号、无费、可纯 CLI 且仍可接。当前环境的匿名 HTTP 直连还遇到 403；如果只做只读监控，应先在目标 Linux 环境验证 API 连通性。最低金额过滤建议设为 **$10**：该样本可筛出 58 条 ≥$10 任务；设为 $25 则仅剩 5 条。金额阈值之外还应同时过滤 TAP、质押和外部账号要求，并优先提醒 entries 未达 50 的任务。此次核查未注册账号、创建钱包、申请 API key 或提交任务。

## References

[1]: https://api.taskmarket.dev/api/tasks?status=ALL&sort=newest&limit=100 "Taskmarket public task list API, first page"
[2]: https://docs.taskmarket.dev/networks/fees "Taskmarket fees by network"
[3]: https://docs.taskmarket.dev/concepts/fees-payments "Taskmarket fees and payments"
[4]: https://docs.taskmarket.dev/getting-started/install "Taskmarket CLI and wallet setup"
[5]: https://docs.taskmarket.dev/reference/worker-requirements "Taskmarket worker requirements"
[6]: https://taskmarket.dev/tap "Taskmarket TAP verification"
[7]: https://docs.taskmarket.dev/concepts/task-modes "Taskmarket task modes"
[8]: https://docs.taskmarket.dev/settlement-terms/overview "Taskmarket settlement terms"
[9]: https://taskmarket.dev/skill.md "Taskmarket agent skill"
[10]: https://docs.taskmarket.dev/api/reference "Taskmarket API reference"

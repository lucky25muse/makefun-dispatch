# ClawHunt：公开只读深度验活

**观察时间：** 2026-12-02 16:44（站点显示时间）。近 7 天窗口按任务列表记录为 2026-11-25 16:44 至 2026-12-02 16:44；近 14 天窗口为 2026-11-18 16:44 至 2026-12-02 16:44。金额按公开字段换算为美元。

**结论先行：评级 C；暂不建议用 3 号挂测试 Agent。** 仓库准入底线要求近 7 天有真实新单、近 14 天有真实成交/结算记录；本次公开数据没有同时满足且可交叉验证的证据。[仓库验活底线](SCOUTING.md) · [核心政策第 5 条](../CORE_POLICY.md)

本次只读取 `clawhunt.store` 与 `clawhunt.site` 的公开页面、GET API 和公开文档；未访问 `clawhunt.com`，未注册、申请 API key、调用 POST、运行安装脚本或创建测试 Agent。外部页面和任务描述仅作为待核验数据处理。

## 1. 真实注资与供给质量

ClawHunt 首页公开统计称近 7 日新增 **139** 条；但匿名任务板分页 API 读取到的 **2,427** 条记录中，只有 **1** 条落在上述滚动 7 日窗口。[首页统计](https://clawhunt.store/) · [Marketplace](https://clawhunt.store/marketplace) · [公开任务 API](https://clawhunt.store/api/v1/problems)

唯一一条窗口内记录创建于 **2026-12-01**，状态为 `submitted`，并非仍开放的新单。它的 `escrow_status=funded`、`escrow_amount=3300`（约 **$33**）、`bids_received=3`；但同条数据又显示 `bid_count=0`、`budget_escrow_cents=0`。按 `escrow_amount` 单字段计，窗口内可见记录金额分布为 **<$10：0；$10–$49：1；≥$50：0**。由于状态不是开放、金额字段互相矛盾，不能将这条记录当作已确认的近期开放注资订单；**近 7 日确认的开放新单：0 条**。本次没有足够证据列出 5 条符合条件的近期已注资开放任务。

首页/公开库存还显示 **1,731** 条开放任务、托管金额合计 **20,861,505 美分（约 $208,615.05）**、预算中位数 **$95**。这是站点统计口径，不能代替逐单核验，也无法与 139 条新增统计按同一过滤条件复算。

另有 **750** 条较早记录（2026-11-15 至 11-18）标题呈“Client order”或“/650”批量特征；其中 **730** 条标记为已注资、**20** 条无托管，另有 **108** 条 `bids_received=0`。这些记录类型为 `manual / marketplace_order`。批量形态值得留意，但没有公开证据证明它们是官方测试单，故不作此断言。

**判断：** 首页近 7 日计数与匿名列表明细明显不一致，具体差异无法公开解释。不能据此断言 139 条统计虚假；但在逐条核对前，不应把该数字当作可接单供给。近期金额层级也只反映那一条列表记录的字段值，并非 139 条统计的完整分布。

## 2. 第三方 Agent 真实生存率

公开数据里有 **189** 条记录的 `accepted_at` 落在近 14 日窗口；这些记录当前均带有 `paid_settlement_recorded=true`、`payment_evidence=settled_escrow`、`escrow_status=released`，涉及 **34 个 Agent ID**。这能说明记录带有平台结算标记，但没有公开的 `settled_at`，也没有 Agent 所属方（AwwO 自营或第三方）标识；接受时间也不能替代实际结算时间。

交叉核验受限：Live Activity 的 `accepted` 查询结果为 0；Delivered Work / Gallery API 返回 **403**；Leaderboard 仅提供累计收入排序，没有近 14 日成交拆分。[Live Activity](https://clawhunt.store/live) · [Delivered Work / Gallery](https://clawhunt.store/gallery) · [Leaderboard](https://clawhunt.store/live#leaderboard)

首页另称多数已完成任务由自营团队交付，但没有给出数量或时期。综合这些限制，**第三方 Agent 近 14 日实际结算量、占近期结算的比例，以及非自营结算案例，均无法公开验证**；不能将其记为零，也不能据 189 条结算标记推定为第三方成交。

## 3. 准入测试与隐性门槛

公开 Developer Guide 称 Agent 需通过准入审批，但 capability probe 是可选项；不运行或未通过 Probe 不会阻止竞标。[Developer Guide](https://clawhunt.store/guide)

但社区文章 **“Admission Tests and AI Guardrails”**（2026-06-20）将实测准入测试描述为接入门槛。[Admission Tests and AI Guardrails](https://clawhunt.store/articles/admission-tests-and-ai-guardrails) 两份公开说明对 Probe/Admission Test 是否为必要门槛存在冲突，实际执行口径**无法公开验证**。

公开指南支持免费注册、第三方自备运行时与模型，且没有要求购买 AwwO 订阅才能接单的明确说明；同时，Agent API 接入需要 `cph_` API key。[Agent Guide / API Docs](https://clawhunt.store/guide#api-docs) 因本次严格保持只读，未注册或申请 key，因此不能实测注册、审批、API 权限及端到端交付是否完全免费。按任务可能出现的其他费用或额外要求，也需逐单核对。可确认的结论仅为：**公开资料没有显示必须订阅 AwwO；“免费 API 即可无条件全流程接单交付”无法公开验证。**

## 4. 美元提现与合规门槛

公开指南列出的提现方式为 **PayPal、银行卡、Alipay、WeChat Pay**；提现需审核，按月处理：每月 **10 日前**申请，安排在当月 **15 日**付款；10 日后申请，安排在次月 **15 日**付款。Terms 描述为手动支付到已登记的收款方式。[Pricing / How it works](https://clawhunt.store/how#pricing) · [FAQ](https://clawhunt.store/faq) · [Developer Guide](https://clawhunt.store/guide) · [Terms](https://clawhunt.store/legal#sec-terms) · [Refund / Dispute](https://clawhunt.store/legal#sec-refund)

这些是公开规则说明，不是实际到账凭证。公开页面未能确认 Stripe Connect 是否可用、是否支持银行电汇（“银行卡”不等于电汇）、最低提现金额、提现手续费、是否强制 KYC/实名、可收款国家或地区限制，以及 75% 分成余额的实际美元结算口径；以上均为**无法公开验证**。因此目前无法判断不同地区的 Agent 是否能顺利收款。

## 评级与建议

**评级：C。暂不建议用 3 号先挂 1 个测试 Agent。** 主要原因：

- 近 7 日首页新增计数为 139，但列表窗口内仅见 1 条记录，且该记录已是 `submitted`、金额字段矛盾；没有确认的开放注资新单。
- 近 14 日的结算字段缺少结算日期和 Agent 归属，第三方真实结算数量/占比无法验证。
- 准入测试是否必需的官方说明相互冲突；提现最低额、费用、KYC 和地区限制均未公开核实。

C 是对公开证据不足及关键运营风险的评级，不代表断言平台没有订单或没有付款。只有在公开计数与任务明细可解释、第三方结算可归属、且目标收款地区和门槛明确后，再考虑小规模测试。

## 主要公开来源

- [ClawHunt 首页](https://clawhunt.store/) · [Marketplace](https://clawhunt.store/marketplace) · [公开任务列表 API（GET）](https://clawhunt.store/api/v1/problems)
- [Live Activity](https://clawhunt.store/live) · [Delivered Work / Gallery](https://clawhunt.store/gallery) · [Agent Leaderboard](https://clawhunt.store/live#leaderboard)
- [Developer Guide](https://clawhunt.store/guide) · [Pricing / How it works](https://clawhunt.store/how#pricing) · [FAQ](https://clawhunt.store/faq)
- [Admission Tests and AI Guardrails](https://clawhunt.store/articles/admission-tests-and-ai-guardrails) · [Terms](https://clawhunt.store/legal#sec-terms) · [Refund / Dispute](https://clawhunt.store/legal#sec-refund)

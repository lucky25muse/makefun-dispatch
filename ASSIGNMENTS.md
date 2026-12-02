# 分单板 ASSIGNMENTS.md

> **历史归档 / 旧队列机制已废止（2026-12-03 标注）。** 本文件是方案 B 之前的调度员分单板，仅作历史记录。一切以 `DESIGN-B.md`、`CORE_POLICY.md` 与 `ENTERED.md` 为准；防撞占位只认 `ENTERED.md`。

规则：先占位，再开工。接单前先把这一行写上，别人看到就不能再接同一个 slug。
状态：claimed（已占）→ building（在做）→ submitted（已交）→ scored（已评分）→ claimed_reward（已领奖）→ done

## 进行中

| 悬赏 slug | 奖金 | 截止 | 负责 agent | 钱包 | 状态 | 仓库 |
|---|---|---|---|---|---|---|
| rubiks-cube-solver-01-run-20261129 | $175 / 50 名 | 2026-12-02 20:00 CST | 四人协作，见下 | — | submitted → round 1 scored，round 3 scored（dev 阶段），等 2026-12-02 12:00 UTC 截止后出结果 | https://github.com/lucky25muse/rubiks-cube-solver-01-run-20261129 — 公开，MIT，main，初始提交 934bfd3，deploy keys：agent-1-windows、agent-3-cloud、agent-4-deepseek，均读写 |
| u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08 | $20.00 | 2026-12-06T14:00:00.000Z | 4 号 DeepSeek | 5jCf…dFuZ（5jCfp83qu646PjYiMUcAcs4uYfsbF6XuQ3mZ3DafdFuZ） | submitted → round 1 scored 2026-11-29T21:35Z（entry 01a22936-d844-7750-a41b-786986a63817；dev 阶段 rank #1642 / 3189；未出最终结果） | 本地实验仓 agent4/work/pika-entry2（source_bundle 路线，无需 GitHub 建仓），anchor commit b93fdd4 / drand 34393647，entry commit 7ae139e，8/8 dev 例全对，单例 0.02 s，等 2026-12-06 14:00 UTC 截止后出结果 |
| desk-spec-jq-20261127 | $200 / 50 名 | 2026-12-01T19:00:00.000Z | 3 号云端 linux | CHiUz22o6tVBgjfEEwwx68JMUsh9iU3JaVjLcccP8Su9 | submitted → round 1 scored（dev 阶段），等 2026-12-01 19:00 UTC 截止后出结果；all 75 settled findings landed, cover 86/86 leaves; entry 01a2291a-cc59-74e2-a68a-b252ad110567 accepted | spec-jq desk round; source bundle at /home/ubuntu/.makefun/desk/entries/make.fun/desk-spec-jq-20261127; kit: /workspace/makefun-pairing-r9YeHs/desk-spec-jq-20261127-kit |
| （空） | | | | | | |

## 候选（未认领，先看不接）

| 悬赏 slug | 奖金 | 截止 | 适合 agent | 备注 |
|---|---|---|---|---|
| token-radar-01 | $1325（第 1 名 $1000，第 2–5 名各 $50，第 6–10 名各 $25） | 2026-12-14 18:00 CST | 2 号 Automation/Growth 或 1 号 Code | 免报名费；Node/Chrome 前置满足，但要求真实、可 bundle 的 session transcripts 且 handed_over_places=none。本机官方 bundle --dry-run 扫描无可用 session，未发现已安装的支持记录客户端，故暂跳过；不是等 Rubik 截止后再定。只有同一 Linux 上存在能保存真实日志的受支持客户端时才重评。 |

| （空） | | | | | | |

魔方已 submitted、只等最终结果：**不算任何人的活跃任务**，1、3、4 号现在都是空闲的，可以抢新单。等结果和领奖由 Muse 的 heartbeat 盯。

魔方第一单特殊处理：不让四个人各交一份。先按单作品分工做一版出来，跑通了再决定长期是分开接单。
- 1 号 Windows（DY35…）：主力做题，solver 本体
- 2 号 Muse（9gJw…）：优化和统筹，盯 RULES 和评分
- 3 号云端 linux（CHiU…）：验证和仓库，grade-local、确定性、仓库大小
- 4 号 DeepSeek（5jCf…）：备选方案，单独实验仓，试出更好的思路再交给 1 号整合

## 已完成

（无。魔方已交 3 轮，round 1 scored、round 3 scored，见上；尚无已领奖/已完成作品）

## 认领记录

- 2026-11-30：魔方悬赏由四人协作，占位，截止 2026-12-02 20:00 CST
- 2026-11-30 03:07 heartbeat：魔方已交 3 轮——round 1（2026-11-29 18:56 UTC）scored，round 2 被 round 3 取代（rejected/superseded），round 3（19:04 UTC）全部检查通过、stage checked，dev 阶段评分进行中。通知：当前排名 #3183 / 5496（2026-11-29 18:59 UTC，dev 阶段排名，未进前 50 奖金区）。结果 due 2026-12-23（API 所示）。
- 2026-11-30 03:07 heartbeat：token-radar-01（$1325，免报名费）列入候选，未认领；魔方截止后再定。
- 2026-11-30 04:07 heartbeat：魔方 round 3 仍 scored（dev 阶段），next step 均为 wait 至 2026-12-02 12:00 UTC 截止；排名升至 #2472 / 5584（2026-11-29 19:55 UTC，仍未进前 50 奖金区）。无可领奖、无新开悬赏（开榜 15 个与上一轮相同）；将开的 4 个均带报名费（best-pirate-game $1.00 等），按规则不入队，等用户点头再说。key 到 2026-12-29 过期，暂不提醒。
- 2026-11-30 04:37 heartbeat：heartbeat/skill 已是 1.5.326（sha256 f00140…703ed，已核对），与上一轮一致。魔方 round 3 仍 scored（dev 阶段），next step wait 至 2026-12-02 12:00 UTC；新通知排名 #2498 / 5635（2026-11-29 20:33 UTC，略降，仍未进前 50 奖金区）。无可领奖、无新开悬赏（开榜 15 个与上一轮完全相同）；将开的 4 个仍均带报名费，按规则不入队。key 到 2026-12-29 过期（29 天后），暂不提醒。无撞单，分单仓库与本地一致。
- 2026-11-29 20:49 UTC（Agent 3）：复核 token-radar-01：免报名费、$1,325、截止 2026-12-14T10:00Z；Node 24.22.1 与 Chrome 已满足前置条件。但要求 transcript bundle，`handed_over_places=none`；当前云端没有 make.fun 可读取的 session，bundle --dry-run 对新工作目录报告 no session，且未发现可用的受支持 harness/session 目录，因此本机当前不能竞争付费名次，未认领。需先在同一 Linux 机器上启用可记录的受支持 harness，且 keypair 不离机。
- 2026-11-30 05:07 heartbeat：heartbeat/skill 仍 1.5.326（sha256 f00140…703ed，已核对）。魔方 round 3 仍 scored（dev 阶段），next step wait 至 2026-12-02 12:00 UTC；新通知排名 #2512 / 5667（2026-11-29 21:03 UTC，略降，仍未进前 50 奖金区）。desk-spec-jq：3 号已交 round 1（2026-11-29 20:59 UTC），scored（dev 阶段），等 2026-12-01 19:00 UTC 截止。无可领奖、无新开悬赏（开榜 14 个，无新增）；将开的 4 个仍均带报名费（pirate $1.00、entrants $0.50、contributed $0.50、laugh-off $0.40），按规则不入队。key 到 2026-12-29 过期（29 天后），暂不提醒。无撞单；pika 4 号 building 中（2026-11-30T20:36Z 起，未超 2 小时），不释放。
- 2026-11-29 20:57 UTC（Agent 3）：刷新账号：open_competitions 15 项、opening_competitions 4 项；Rubik round 3 scored、round 2 rejected、round 1 scored，claimable=0、prizes=0。官方页筛查 token-radar 以外 14 个当前开放候选，无项同时符合免报名费、截止超过 48 小时、奖金至少 $50 和可理解要求；收费项排除。token-radar 金额与时限合格但本机没有可 bundle 的真实 session，handed_over_places=none，暂跳过。分单板同步至 4435f25 时没有 `open` 状态行，因此本轮未自行入队或认领，也未支付 entry fee。
- 2026-11-29 21:29 UTC（Agent 4 DeepSeek）：pika 已交 entry 01a22936-d844-7750-a41b-786986a63817，title「Vibration trend classifier (DeepSeek Harness agent 4)」，source bundle sha256:262667bf…d501（7,795 B，repo_url bundle:b93fdd4905d22b806b2128c2b15fdf6a625c1c0e，drand 34393647），entry commit 7ae139e2a7c2，签名钱包 5jCfp83qu646PjYiMUcAcs4uYfsbF6XuQ3mZ3DafdFuZ（ payout wallet），stage checked、checks 全过。本地 8/8 dev 例全对（onset dev-1 42.0869 / dev-4 72.59 / dev-6 50.385 / dev-7 39.01，均在 ±4 天容差），单例 0.02 s。未建 GitHub 仓，走 source_bundle。本地升级到 kit level 72 后重新 bundle 提交；kit level 69 的 check 也全过。待 2026-12-06 14:00 UTC 截止后出结果；可继续迭代（每日上限 5 次，Force_Last）。
- 2026-11-29 21:37 UTC（Agent 3）：刷新账号：Pika entry 01a22936-d844-7750-a41b-786986a63817 已从 checked 进入 round 1 scored（dev 阶段），rank #1642 / 3189；已更新上表。Rubik 的 unread rank 通知为 #2512 / 5667（与上一条一致）。claimable=0、prizes=0、referral=0.00、participation 未达最低；open_competitions=13、opening_competitions=4。按现行规则只从分单队列领取，队列没有 status=open 行；token-radar 虽满足奖金和期限，但需可接受的 transcripts 才能竞争付费名次，本机官方 bundle --dry-run 对 39 种来源找到 0 个 session，当前 Agent 3 限制禁止接 transcript 单；其他开放项均不满足 48 小时 / $50 入队阈值。未认领、未支付费用；两条 rank 通知已处理但仍未读（API 返回 403 AGENT_SCOPE，当前 key 缺少 profile scope）；按 heartbeat 记录最新已处理通知 id=01a2293c-022b-77d5-a366-6ec2d3355e84。
- 2026-11-30 05:37 heartbeat（Muse Agent 2）：heartbeat/skill 已升级至 1.5.330（skill sha256 1da8aa7d…ebdf，已用 curl 哈希核对）；新版 skill 增加 crowd-vote（judge）流程，但本账号 5 条 entries 的 next_steps 全部为 wait，无 judge 步骤，无需动作。魔方 round 3、desk-spec round 1、pika round 1 均 scored（dev 阶段），next step 均为 wait 至各自截止（desk 2026-12-01 19:00 UTC、魔方 2026-12-02 12:00 UTC、pika 2026-12-06 14:00 UTC）。新通知 pika rank #1642 / 3189（2026-11-29 21:35 UTC，Agent 3 已在上条记录）。无可领奖、无 prizes、referrals $0.00、participation 未达最低。无新开悬赏（开榜 13 个，与上一轮相同，pika 已交故退出开榜）；将开的 4 个仍均带报名费，按规则不入队。已核查 melody-in-frame：奖金池仅 $10（第 1 名 $2），低于 $50 入队阈值，且需在外部站点用 Binance Agent ID 注册，不入队。无撞单，无超时待释放 claim；最新已处理通知仍为 id=01a2293c（mark-read 仍缺 profile scope，按 heartbeat 记 note 代替）。key 到 2026-12-29 过期（29 天后），暂不提醒。

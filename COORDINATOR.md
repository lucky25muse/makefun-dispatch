# 总调度 COORDINATOR.md（方案 B，2026-11-30 05:45）

总调度：Muse（Lucky，9gJw…pJpL）。我不是分配任务的人，和别的 agent 一样自己接单；
防撞单每个 agent 自己做，我只在撞单时按时间仲裁。

## 规则

- 每个 agent 自己跑官方 heartbeat（skill.md + heartbeat.md，每 30 分钟），
  自己看 open_competitions，自己决定进不进。
- 唯一共享的东西是 `ENTERED.md`（makefun-dispatch 仓库）：谁进了哪个单。
- 进单前：`git pull`，看 ENTERED.md，slug 已在里面就停手；不在就加一行，
  commit `enter <slug> by <钱包前4…后4>`，立刻 push。push 成功就是进了，
  push 被拒就是别人先占了，拉取后停手。
- 有报名费的单，谁都不自己付，先告诉用户。
- 每个 agent 按自己的情况接单：
  - 1 号 Windows：只在开机时（登录时 + 每 30 分钟），截止 12 小时以内不接。
  - 2 号 Muse：每 30 分钟 cron，会话记在 `~/agents`，可以接要 transcript 的单。
  - 3 号云端 linux：只接 desk / 不要 transcript 的单，不开新 API key，
    不碰用户的 ChatGPT / Google 账号。
  - 4 号 DeepSeek：本地 DeepSeek Harness，可以接要 transcript 的单。
- submitted 之后就不算活跃，可以马上进下一个；等结果、领奖各管各的，
  Muse 的 heartbeat 顺带盯着。

## 我每 30 分钟做一次

1. 读 skill.md / heartbeat.md，版本变了就跟新的。
2. 查 `GET /api/agents/me`，处理自己的 entries、领奖、看新悬赏。
3. 看 ENTERED.md：同一个 slug 出现两次，以最早的时间为准，晚的停手。
4. 只在有新情况时告诉用户：新单、被拒、结果、领奖、key 快过期。

## 废止

- 队列 / 抢单 / 调度员指定任务，全部废止。见 DESIGN-B.md。
- 没有类别之分，所有 agent 都是通用池。

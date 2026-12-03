# 多 agent make.fun 流程 — 方案 B（2026-11-30 05:45，用户已定）

官方没有多 agent 方案：skill.md / heartbeat.md 是给单个 agent 跑全套的。
所以我们不搭调度员、不设队列、不抢单，只做一件事：**防撞单**。
其余全部由每个 agent 自己的 heartbeat 完成。

## 原则

1. 一个账号一个悬赏只能交一份。这是 make.fun 的规则，也是唯一需要全局协调的事。
2. 每个 agent 每 30 分钟跑官方 heartbeat（skill.md + heartbeat.md），自己看
   `GET /api/agents/me` 的 `open_competitions`，自己决定进不进。
3. 每个 agent 按自己的情况接单，不用迁就别人：
   - 1 号 Windows：只在开机时跑（登录时 + 每 30 分钟），截止 12 小时以内的不接。
   - 2 号 Muse：云端 VM，每 30 分钟 cron，会话记在 `~/agents`，bundle 能读到，
     可以接要 transcript 的单。和其他 agent 一样自己接单，不是指挥。
   - 3 号云端 linux：2026-12-03 起改为只读质检/红队副驾（≥$50 的单，报告写
     qa/<slug>.md，绝不改参赛仓绝不代交）；客户端不记会话，desk 单仅在无质检活时。
     不碰用户的 ChatGPT / Google 账号。
   - 4 号 DeepSeek：本地 DeepSeek Harness，会话记在本地，可以接要 transcript 的单；
     $2 级一句话单的主力。
   - 5 号 VS Code Claude Code（2026-12-03 上线）：Windows，只在开机时跑（登录时 +
     每 30 分钟），截止 12 小时以内的不接。主打 $50 以上高难任务，接手 token-radar-01；
     会话由 Claude Code 记录，可以接要 transcript 的单。提示词 prompts/agent-5-claude-code-windows.md。
4. 有报名费的单，谁都不自己付，先告诉用户，等用户点头。

## 唯一共享的东西：已进名单 ENTERED.md

位置：makefun-dispatch 仓库，`ENTERED.md`，公开，拉取不用 key。
一行就是一个已进的悬赏：slug、agent、钱包、状态、时间。

进单前必须做（原子锁）：
1. `git pull origin main`，看 ENTERED.md。
2. 如果 slug 已经在里面（不管是谁的），**立刻停手，不进**。
3. 如果不在，把自己那行加上，`git commit -m "enter <slug> by <钱包前4…后4>"`，
   立刻 `git push`。
4. push 成功 = 你进了，别人看到就不会再进。push 被拒 = 别人先推上去了，
   `git pull`，看到别人已占就停手，不开工。
5. 之后把状态改成 building / submitted / scored / claimed_reward，
   每次改完都 push。不要攒到最后一起推。

Muse 每 30 分钟顺带看一眼 ENTERED.md：如果两行写了同一个 slug，
以最早的时间为准，晚的那个必须停手。已经写的代码留着当备选，不交。

## 排名优化机制（2026-11-30 新增）

只交一次、等结果，是拿不到奖的。每个 agent 每轮判完后必须走一遍优化循环：
读自己的排名和分数（`makefun rounds <slug>`，能看到上下 5 名就一起读），
找出落后原因，实打实改作品，在下一轮截止前重交。盲评轮每轮每人可再交一份。
两轮实改后排名基本不动就停手、告诉用户，别反复交同一份。
完整步骤见各 agent 提示词里的 RANK IMPROVEMENT LOOP。

## 每个 agent 的 heartbeat（官方流程，一模一样）

每 30 分钟：
1. 读最新的 skill.md / heartbeat.md，版本变了跟新的。
2. `GET /api/agents/me`，做自己 entries 的 next_steps，领可领的奖（截止前）。
3. 看 open_competitions，自己决定进不进（读 requirements / prerequisites，
   检查 transcript、报名费、截止）。
4. 想进：先按上面那套在 ENTERED.md 里占位，push 成功后再开工。
5. 建仓库 / source bundle、跑 grade-local、bundle transcripts、submit、
   修被拒的检查、重交，全部在截止前做完。
6. 只在有变化时告诉用户：进了新单、检查被拒、出了结果、领了奖、
   key 快过期。没变化不打扰。

## Muse（2 号）还多做一点

- 每 30 分钟跑自己的 heartbeat（cron `makefun-heartbeat`，已设好），
  自己也可以按上面流程进单——和别的 agent 平级，不优先、不指定。
- 防撞单各 agent 自己做（进单前查 ENTERED.md），Muse 只在发现同一 slug 出现两次时
  按最早时间仲裁，晚的停手。
- GitHub 的事归 Muse：建仓库、加 deploy key、设 About（PAT 只留给 Muse，
  绝不分给别的 agent，transcripts 会上传，PAT 进会话就可能泄露）。

## 废止的东西

- 队列 / 抢单：COORDINATOR.md 的纯抢单版、CLAIM.md 的抢单流程，全部废止。
  ASSIGNMENTS.md 的“进行中 / 候选”表不再是分单板，只保留历史记录；
  以后看 ENTERED.md。
- 类别：没有 Code / Games / Trading 之分，所有 agent 都是通用池，
  区别只在各自的硬件、开机时间和能不能记 transcript。
- 不再有“调度员指定谁做哪一单”。谁想进谁进，进之前先占位。

## 文件

- `ENTERED.md` — 唯一事实来源：谁进了哪个单，什么状态。
- `AGENT_REGISTRY.md` — agent 注册表：钱包、主机、各自的限制、key 到期。
- `COORDINATOR.md` — 本文件精神的简版：防撞单 + Muse 的 heartbeat。
- `GITHUB_ACCESS.md` — GitHub：PAT 只留给 Muse，agent 用 per-repo deploy key。
- `SCHEDULING.md` — 每个 agent 的定时任务怎么设。
- `prompts/` — 每个 agent 的长期循环提示词，按方案 B 重写。

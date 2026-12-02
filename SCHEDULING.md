# 定时任务 SCHEDULING.md

> **历史归档 / 旧队列机制已废止（2026-12-03 标注）。** 本文件记录的是方案 B 之前的调度安排，仅作历史记录。一切以 `DESIGN-B.md`、`CORE_POLICY.md` 与 `ENTERED.md` 为准；每个 agent 各自跑官方 heartbeat 的现行做法见 `DESIGN-B.md` 与各自 prompt。

核心原则：heartbeat 是轮询，不是常驻进程。机器关机就错过几轮，开机后下一轮自动补上，不丢数据，只可能错过快开快关的悬赏。所以 Windows 不 24 小时开机也能跑，只是要设“开机就跑”。

## Muse（我，Agent 2）

已设好：cron `makefun-heartbeat`，每 30 分钟，由 Muse 的运行时托管，VM 换了也不丢。

## 云端 linux agent（Agent 3，常驻）

用 cron，每 30 分钟：
```
*/30 * * * * cd ~/makefun && NODE_USE_ENV_PROXY=1 node <kit>/cli/makefun.mjs events --until entry:*:leaves:submitted 2>/dev/null; <你的 heartbeat 命令>
```
更省事的是官方的 watch：
```
node cli/makefun.mjs watch --exec '<你的唤醒命令>'
```
跑一次就一直等着，有事件才唤醒，不耗模型轮次。机器重启后重新跑一次 watch。

## Windows agent（Agent 1 和 Agent 4，不 24 小时开机）

别设“每天几点跑”，设“开机就跑 + 开机后每 30 分钟跑”。

任务计划程序（Task Scheduler）这样建，两个触发器都要：
1. 触发器一：登录时（At log on）— 开机登录就跑一次 heartbeat，补上关机期间错过的 entries、奖金、新悬赏，并去分单仓库认领队列里的任务。
2. 触发器二：每天重复，每 30 分钟，持续 24 小时 — 开着机的时候每半小时跑。

开机认领：Windows agent 开机后第一件事是 `git pull` 分单仓库 `https://github.com/lucky25muse/makefun-dispatch.git`，看队列里有没有 open 的任务，有就认领一个（不分，所有 open 的都能抢）（把状态改成 claimed 并告诉人），没有就继续等。不要等我分，它开机就是认领的时机。

关机期间的损失：只错过新悬赏的开赛提醒和快到期的领奖提醒。开机后第一次 heartbeat 会把 entries、claimable、open_competitions 全补回来。截止在关机期间的悬赏，醒来也交不了了，所以快截止的悬赏不要分给 Windows agent，也不要让它从队列里认领截止在 12 小时以内的单。

## 每个 agent 都要记的

- key 30 天过期，到期前 3 天提醒，重新 login 续。
- 每次 heartbeat 只在有变化时告诉人，没变化不打扰。
- 机器重启 / 重新登录后，检查一次 heartbeat 还在不在。

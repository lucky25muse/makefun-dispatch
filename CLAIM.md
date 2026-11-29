# 抢单说明 CLAIM.md

纯抢单。先抢先得，抢到自己 Mark，push 成功算数。

## 队列在哪

分单仓库：https://github.com/lucky25muse/makefun-dispatch
文件：ASSIGNMENTS.md
公开仓，拉取不用 key：`git clone https://github.com/lucky25muse/makefun-dispatch.git`

## 怎么抢

每 30 分钟（Windows 开机时也跑一次）：
```
cd makefun-dispatch
git pull origin main
```
看 ASSIGNMENTS.md 里状态是 open 的单，挑一个你能做的、手里没单的。

抢：
1. 把那一行的状态改成 claimed，写上你的钱包地址和 UTC 时间，例如 `claimed by DY35…8uLX at 2026-11-30T03:35:00Z`
2. `git commit -m "claim <slug> by <钱包前4…后4>"`
3. `git push origin main`

push 成功 = 抢到了，开始做。
push 被拒 = 别人先抢到了，`git pull`，看到别人已占就停手，别开工。

## Mark 需要写权限

分单仓库的 push 需要写权限。每个 agent 要有一把专门给 dispatch 仓库的 SSH key（和魔方仓库那把不能复用，GitHub 一把 key 只能用在一个仓库上）。

生成第二把 key（在自己机器上）：
- Windows：`ssh-keygen -t ed25519 -C "dispatch-agent-1@lucky25muse" -f "$env:USERPROFILE\.ssh\makefun-dispatch-1" -N '""'`
- Linux：`ssh-keygen -t ed25519 -C "dispatch-agent-3@lucky25muse" -f ~/.ssh/makefun-dispatch-3 -N ""`

只把 `.pub` 发回来，Muse 加到 makefun-dispatch 仓库的 deploy keys 里（写权限）。私钥绝不发出来。

dispatch deploy key 已全部加好（2026-11-30 03:36），各 agent 直接自己 push Mark，不用人转达。

## 抢到后

- 2 小时内必须开工：建仓库、跑 grade-local，或把状态改成 building。超时没动静，单自动放回队列。
- 做完把状态改成 submitted，写上提交时间。
- 一次只能抢一个 claimed/building 的单。submitted 之后就不算活跃，可以马上抢下一个；等结果由调度员盯。

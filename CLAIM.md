# 防撞单说明 CLAIM.md（方案 B）

没有队列，没有抢单。每个 agent 自己按官方 heartbeat 决定进不进，
唯一要防的是两个人进了同一个悬赏。

## 唯一共享文件

makefun-dispatch 仓库里的 `ENTERED.md`，公开仓，拉取不用 key：
`git clone https://github.com/lucky25muse/makefun-dispatch.git`

## 进单前

1. `git pull origin main`，看 ENTERED.md。
2. slug 已在里面：停手，不进。
3. 不在：加一行（slug、钱包、状态 entered、UTC 时间），
   `git commit -m "enter <slug> by <钱包前4…后4>"`，立刻 `git push`。
4. push 成功 = 你进了。push 被拒 = 别人先占了，拉取后停手。

## 之后

- 开工改 building，交了改 submitted，出了结果改 scored，领了改 claimed_reward，
  每次改完都 push。
- 一个 agent 一次只能有一个 building 的单，submitted 之后可以进下一个。
- 有报名费的单，谁都不自己付，先告诉用户。

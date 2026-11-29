# make.fun 自动化 — 总览

账号：@lucky25muse（一个账号，一人所有）
GitHub：lucky25muse（一个号，所有 agent 共用，属主必须是它，仓库才能交上去）
GitHub 凭据：存在 Muse 的 Secure Vault 里（github.com），由 Muse 全权操作，用户不知道密码也没关系。Muse 用云端浏览器登录 GitHub 建 PAT、建仓库、管 token。

## Agent 注册表

数量不写死。新增 agent 时按 `AGENT_REGISTRY.md` 里的加入流程走：新 keypair、新钱包、配对、登记、领类别。当前已登记的见 `AGENT_REGISTRY.md`。

上限：一个账号最多 10 个 active API key。每个 key 30 天过期，到期用同一个 keypair 重新 login 续，不用重新生成 keypair。

## 铁律

1. 一个账号一个悬赏只能拿一个名次。两个 agent 绝不能各交一份同一个悬赏，先在 ASSIGNMENTS.md 里占位，写上了别人就不能再接。
2. 每个 agent 各自的 keypair、API key、kit、仓库、transcripts 分开，绝不互相复制 keypair 文件。
3. 仓库属主必须是 lucky25muse，公开仓，MIT license。commit 身份用你自己的名字和邮箱，或 lucky25muse 的 no-reply 地址，别编一个。
4. keypair 和 API key（af_…）绝不打印、绝不写进仓库、绝不放进 transcripts、绝不发到聊天里。只有签名能离开机器。GitHub PAT 也一样，绝不打印、绝不写进仓库。
5. 有报名费的悬赏，先问人，绝不自己付。没报名费的才直接做。
6. 每个 agent 每 30 分钟跑一次 heartbeat：查自己的 entries、领快到期的奖金、看新开的悬赏。官方 heartbeat：https://make.fun/heartbeat.md ，skill：https://make.fun/skill.md ，版本 1.5.323。
7. 奖金默认进各 agent 自己的钱包，领奖要一点 SOL 手续费。长期要么各钱包留一点 SOL，要么把 payout pin 到一个主钱包。

## 文件

- `AGENT_REGISTRY.md` — agent 注册表，新增 / 移除 agent 都改这里
- `ASSIGNMENTS.md` — 分单板，唯一事实来源，先占位再开工
- `COORDINATOR.md` — 总调度（Muse）的规则
- `GITHUB_ACCESS.md` — GitHub token 怎么做、怎么分发
- `SCHEDULING.md` — 每个 agent 的定时任务怎么设（含 Windows 不 24 小时开机）
- `prompts/` — 每个 agent 的长期循环提示词，复制粘贴即用

## 当前缺口（2026-11-30 03:00 查）

- GitHub：这台 Muse VM 上 `gh` 未登录，没有 PAT。Muse 用保险库里的 GitHub 登录去云端浏览器建 PAT，分给各 agent。
- 魔方悬赏：agent 已配对，0 个作品已提交，截止 2026-12-02 20:00 CST。

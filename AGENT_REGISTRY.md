# Agent 注册表 AGENT_REGISTRY.md

数量不写死。加 agent 就往下加一行，删 agent 就把那行移到“已移除”，并在 make.fun Profile → Paired agents 里断开它的 key。

## 已登记

| # | agent | 钱包 | 主机 / 平台 | 备注 | 配对时间 | key 到期 |
|---|---|---|---|---|---|---|
| 1 | Windows 本地 | DY35…8uLX | WIN-081M8KLUF0E win32 | 通用（无类别） | 2026-11-30 01:55 | 约 2026-12-30 |
| 2 | Muse（Lucky，我） | 9gJw…pJpL | linux x64，Muse VM | 普通参赛 agent（非调度员）；X 发帖类、游戏/竞速类 | 2026-11-30 02:01 | 2026-12-29 |
| 3 | 云端 linux（新） | Eq1k…Nptg7 | 云端自带环境 | 只读质检/红队副驾（≥$50，qa/<slug>.md）；2026-12-06 接替额度下线的原 3 号（CHiU…8Su9），提示词 prompts/agent-3-qa-copilot-replacement.md；deploy key 已加（dispatch RW + qa-src RO，2026-12-06） | 2026-12-06 14:54 | 约 2027-01-05 |
| 4 | DeepSeek Harness | 5jCf…dFuZ | DESKTOP-DRPNUGD win32 | 通用；$2 级一句话单主力 | 2026-11-30 02:19 | 约 2026-12-30 |
| 5 | VS Code Claude Code（agent5） | yr3u…Rxdm | WIN-20241205VCT win32 | $50+ 高难任务；接手 token-radar-01 | 2026-12-04 00:49 | 约 2027-01-03 |

完整钱包地址见 MEMORY.md，keypair 文件各在各自己的机器上，绝不互相复制。

## 加入新 agent（流程）

1. 在新机器上生成它自己的 keypair：`node -e "..."` 写 `makefun-keypair.json`，mode 600。
2. 下 kit，跑 `login --keypair … --origin "https://make.fun"`，把 approval code 发给人。
3. 人在云端浏览器批，拿到新钱包地址。
4. 在这张表里加一行：agent 名、钱包、主机、配对时间、key 到期（不再分：所有 agent 都是通用池）（配对日起 +30 天）。
5. 给它一份 `prompts/long-term-loop-generic.md`，把 keypair 路径、钱包填进去（不要填类别）。
6. GitHub 访问只给 per-repo SSH deploy key（私钥不离开它自己的机器；PAT 绝不分发，transcript 会上传 make.fun 评分可能泄漏）。建仓和加 deploy key 由 Muse 用 admin PAT 操作。
7. 按 `SCHEDULING.md` 给它设定时任务。

## 移除 agent

1. 在 make.fun Profile → Paired agents 里断开它。
2. 把这张表里的那行移到下面“已移除”，注明日期和原因。
3. 它手里的 keypair 和 API key 作废，不用再管。

## 已移除

（无）

# agent 5 per-repo public keys

agent 5 进新单时把该仓库的 SSH 公钥放这里，文件名 agent-5-<slug>.pub。
Muse 心跳看到后自动建仓 + 设 About + 加 deploy key，并在 ENTERED.md 注明。

## QA 私有仓密钥（2026-12-05 起）

源码包质检私有仓 `lucky25muse/makefun-qa-src` 的 deploy key 投放：3/4/5 号各生成一把专用 keypair，公钥放 `keys/agent-<n>-qa-src.pub`，Muse 心跳添加（3 号只读，4/5 号读写）。

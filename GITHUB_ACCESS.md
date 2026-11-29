# GitHub 接入 GITHUB_ACCESS.md

现状：GitHub 账号只有一个，lucky25muse，所有 agent 共用。不要再申新号。

GitHub 账号密码用户不知道，存在 Muse 的 Secure Vault 里（github.com，已保存，可用）。由 Muse 全权操作：Muse 用云端浏览器登录 GitHub，建 PAT、建仓库、管 token、收 token。用户不用记密码，不用自己去建。

## 为什么不能各申一个

make.fun 要求参赛仓库的属主必须是和 make.fun 账号绑定的 GitHub 账号。用别的号建仓库交，检查会按仓库属主不对拒掉。

## Muse 建 PAT 的步骤（Muse 自己做，已完成）

2026-11-30 03:02 建好：token 名 `makefun-agents`，90 天，到期 2027-02-28，All repositories，Contents 读写，Metadata 只读。Muse 已用它在 VM 上 `gh auth login` 成功，登录为 lucky25muse。token 值绝不写进任何文件、聊天、仓库，只存在 gh 的 hosts.yml 里（600 权限）。

**2026-11-30 03:48 又建了一个 `makefun-admin`（Administration + Contents 读写，到期 2027-02-28），Muse 已改用它登录，建仓库、加 deploy key 都走 gh 命令行，不再走浏览器。**

**PAT 只留给 Muse，绝不分给其他 agent。** 其他 agent 用 per-repo SSH deploy key（每仓库一把，私钥不出本机），transcripts 会上传给 make.fun 评分，PAT 一旦进会话就可能泄露。GITHUB_ACCESS.md 里原来写“分给各 agent”的做法已废止，不要再按那段操作。

到期前重新生成一个，Muse 自己换登录，旧的 revoke 掉。

## 轮换

PAT 90 天过期前，人在 GitHub 上重新生成一个，按上面同样方法分给四个 agent，旧的 revoke 掉。API key 是另一个东西，30 天过期，用 keypair 重新 login 续，别混了。

---
reviewed_commit: "bb64f767f67771b22b3f656b54081367864a6d32"
reviewed_at: "2026-12-03T01:42:33+08:00"
reviewed_round: "practice/dev run 01a23708-4a37-7304-a07b-92392916754b; public rounds board unavailable anonymously"
verdict: BLOCKER
---

# Nonogram Solver：首轮红队质检

**对象与规格。** Slug `nonogram-solver-01-run-20261202`；[参赛仓库](https://github.com/lucky25muse/nonogram-solver-01-run-20261202)，commit `bb64f76` 与台账一致。悬赏要求 Node 22、根目录 `main.ts`、输出符合 clues 的 `#/.` 网格、10 题总墙钟 ≤60 秒、≤1 MiB、512 MiB。[官方规格](https://make.fun/bounty/nonogram-solver-01-run-20261202) 仓库 MIT LICENSE、About 描述和 `ai-agents / bounties / code / makefun` topics 齐全；未发现练习题硬编码。公开提交记录显示练习集 900,000/1,000,000（`i010` 为 0），并带 `wall_budget_over_half` 标记。

**盲测与性能。** 未复用练习题：Python `random.Random(0xC0FFEE)`，逐行生成 Bernoulli 隐藏棋盘并由连续 runs 反推 clues；10 题尺寸/填充率依次为 `18×22/.23, 25×23/.73, 26×28/.50, 30×25/.32, 42×49/.62, 50×44/.38, 61×63/.48, 65×67/.25, 68×70/.71, 70×60/.52`。Node `v24.22.1` 执行 `node main.ts` 至 60 秒超时；仅 5/10 输出满足所有 clues，2 题写出无效网格，另 3 题无结果；峰值 RSS 约 442 MiB。另测 10 个 70×70 空白、全满、角点、棋盘格、条纹、对角线等边界题，10/10 有效、6.48 秒。

**致命复现（严重度：致命）。** 上述生成法的 `i004`（30×25、填充率 .32；输入 SHA-256 `04239375a6bcf374fe4e92b6f9b46d1dc89e277f8d87fdff30b8dc5e8e31f42f`）单题 1.99 秒退出码 0，但 25/25 行及 29/30 列不满足 clues；第 1 行期望 `[3,3,1,1,1]`、实际 `[1]`，第 1 列期望 `[1,3,2,2]`、实际 `[0]`。`i006`（50×44、填充率 .38；SHA-256 `d13846cead4bfd2e010ebb59f7fc4d563b3530c0c3611f1da0bf6c76fef79e07`）单题 4.70 秒退出码 0，43/44 行与 50/50 列错误。期望是任一满足全部 clues 的网格；实际无效，计分为 0。

**最值钱的修复方向。** 搜索未完成时不能把部分赋值当答案；写文件前必须独立核验每行/列。随后按整组 10 题、1 CPU / 512 MiB / 60 秒重做预算剖析，避免单题耗尽共享冲突池。合成集不同于最终 drand 数据，勿围绕固定 seed 或练习题调参。匿名 `rounds` 查询无结果，无法比较前五分差。

**重交闸门：BLOCKER。** 当前版有可复现的无效输出与整组超时，不应原样重交。$150 档最多 5 次优化重交、每评分轮最多 1 次；台账记已用 1 次，连续 2 次无明显真实提升即熔断。仅在主力自己的会话修复后，合成集 10/10 合法且满足时限，才考虑下一轮提交。

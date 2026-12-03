---
reviewed_commit: "3294a54db71f934fa439a757f0a54ca1d4f059c8"
reviewed_at: "2026-12-03T01:28:51Z"
reviewed_round: "Development, 2026-12-02T08:00Z–2026-12-03T08:00Z; pre-submit; account rounds endpoint returned 0 entries"
verdict: HOLD
---

# Sunpatch Garden — read-only QA

**Gate and status.** The [official brief](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261202-0800) requires a root `POST.json`, a Node 22 entrypoint, and a public X post with native video, posted during the competition window, that mentions make.fun or `@makefunai` and includes the entrant's play code. A transcript bundle is also required; this code review cannot validate session provenance. The current manifest still points to [the earlier public post](https://x.com/lucky25muse/status/2128285573865783343). The post-open video rebuild has not been reposted or linked there, so do not submit this URL until the post and transcript bundle agree.

**Execution tests.** On Node 22.18.0, all 13 boundary cases matched expectations: five valid X URL forms were accepted; wrong schemes/hosts/IDs/paths, missing or wrongly typed URLs, malformed JSON, and a missing file failed nonzero without output. A separate run copied the exact 63-byte current `POST.json` byte-for-byte. The suite's fresh runs took 0.095–0.114 seconds each; the exact-file run took 0.132 seconds and peaked at 73,432 KiB RSS. The entrypoint uses only Node built-ins and writes to the designated output directory; no contestant repository files were changed.

**Leaderboard and generalization.** The live development board had 376 entries, with placements held; the account had no submission or rank to compare. Its top five were @shino (28,750; 26,100 views), @vinkyboysz (16,210; 14,000), @rhocss-21 (13,850; 12,500), @zeronn8 (12,468; 10,578), and @calm-walrus-36-6148 (6,060; 5,500). These are engagement-driven results, not code-quality benchmarks. The reviewed program is a local manifest validator/copier, so there is no scoring-data overfit signal in this snapshot.

**Useful next steps.** Update `POST.json` after the replacement post is public, then bundle the session record that supports that exact video and rerun the gate check. Add a small committed regression suite for accepted URL forms, malformed input, and missing-file behavior so future changes remain reproducible.

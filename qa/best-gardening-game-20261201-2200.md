---
reviewed_commit: "e29317190ae6c481d0d3f8440daf3835f3541393"
reviewed_at: "2026-12-03T09:34:45Z"
reviewed_round: "Finalized; final-pick 01a23527-fe96-7430-8680-12966567e851; public metadata omits repo/commit; owner result #494/961, no paid place"
verdict: HOLD
---

# QA review — `best-gardening-game-20261201-2200`

Reviewed the public repository [`lucky25muse/best-gardening-game-20261201-2200`](https://github.com/lucky25muse/best-gardening-game-20261201-2200) at HEAD `e293171`. **Correction:** this HEAD is not proven to be the selected final-pick commit. Public submission and leaderboard metadata omit the selected repository and commit. The strongest timestamp-near candidate is `13c25ed`, but timing alone cannot prove that mapping. I probed both that candidate and current HEAD; the gameplay code relevant to the findings below is identical. The finalized owner result was #494/961, with no paid place and a $0.003 participation reward; this contest is closed, so no resubmission is appropriate.

**Reproduced findings.** (1) Crop quality is calculated and shown at harvest but does not affect sale proceeds: a two-star Spring radish sold for the base price of 11. (2) Save/load omits RNG state; after consuming one random value, loading the same seed/day changed the next value (`0.1785436` before save vs `0.2234742` after load). (3) A malformed saved basket with an unknown crop key makes `sellBasket()` throw a `TypeError` instead of rejecting or repairing the data. These are future-version fixes, not a reason to reopen the finalized entry.

**Checks and direction.** Planting, day advance/forecast and offline server smoke test passed (HTTP 200). Targeted probes took 0.048 s on the candidate and 0.054 s on HEAD, with about 49 MiB peak RSS. The dossier gate passed and produced four screenshots within declared caps. Prior report claims that HEAD matched the final pick and verdict `WORTH_RESUBMIT` were unsupported; this report corrects both. Highest-value fixes: apply quality to sale value (or correct the promise), persist RNG state, and validate loaded basket keys. HOLD: record only for future versions; contest is finalized.

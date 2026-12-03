reviewed_commit: 5f6ee63a6858a263454ae3d39b347b90de6843f9
reviewed_at: 2026-12-03T17:27:32Z
reviewed_round: 6
submission_id: 01a23cd8-f2df-763d-bda6-bda4a000ca68

verdict: **BLOCKER**

# Token Radar QA — round 6

**Target.** Public repository [`lucky25muse/token-radar-01`](https://github.com/lucky25muse/token-radar-01/tree/5f6ee63a6858a263454ae3d39b347b90de6843f9), HEAD `5f6ee63`. Official status is scored in round 6 with no outcome yet. Review was read-only; no contestant-repository files were changed.

**Changes checked.** The prior watchlist bypass is fixed: `buildBoard` now applies `isLaunchCandidate` before adding watchlist entries. Live-token and wrapped watchlist cases were excluded and shown in the set-aside view. The old farm-plan mismatch is also fixed: `farmSteps` and `farmBudget` derive from one itemized `farmCostItems` model; the dashboard's mirrored computation matches its board data.

**Tests.** On Node v24.22.1, I ran `main.ts`, the repository's `check/gate.mjs`, and a custom synthetic harness in a network-disabled sandbox with the repository mounted read-only. A 324-protocol fixture with 104 watchlist items produced 322 ranked rows; the self-check accepted it and all seven gate rows passed. Across 49 farm-budget combinations (seven TVL thresholds × seven age/hold boundaries), the budget's cash and all-in totals matched the itemized cost model; model and dashboard budget payloads matched, and all emitted plans had seven steps. A 10,003-protocol synthetic build completed in 0.238 seconds. These synthetic results do not measure held-out judge accuracy.

**Eligibility gap: bridged and restaked products remain rankable.** The stated eligibility rule excludes bridged products, but the predicate's name regex only checks `wrapped|staked|staking`; it misses `bridged` and also misses a restaked product whose category is not the exact `Restaked BTC` label. Reproducible rows in the synthetic fixture, with market cap, Gecko ID and symbol all `null`:

```json
{"slug":"watch-bridged","name":"Bridged USDC","category":"Dexes"}
{"slug":"watch-restaked","name":"Restaked ETH","category":"Lending"}
```

**Expected:** both are set aside, not ranked. **Actual:** both pass `isLaunchCandidate` and appear on the board. The gate repeats the same incomplete predicate, so its coverage row passes despite the leak. This conflicts with the repository's own eligibility description and can pollute the core pre-token ranking if such records occur in the snapshot.

**Leaderboard context.** The official development board shows #19,555 of 24,907 and judge score 656,209 (displayed interval 599,972–712,446); the top five score 965,208–966,767. Their titles claim held-out validation, peer-based odds and net-per-hour farm plans; these claims were not independently verified because the sealed snapshot is unavailable. Do not tune to the development rank alone.

**Direction.** Extend the eligibility rule and independent gate to cover bridged/restaked products (or use explicit source relationships), and add regression cases proving they never enter either the watchlist or below-floor ranking. Keep them visible in the set-aside view. Re-run held-out comparisons before using any model change.

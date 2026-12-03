reviewed_commit: 6acdcc7abbbd4ef9f2417532fb45c12224a5adad
reviewed_at: 2026-12-03T06:23:49Z
reviewed_round: 5

verdict: **BLOCKER**

# token-radar-01 QA

**Target.** Public repository `lucky25muse/token-radar-01`; its HEAD matches the reviewed commit. Root `main.ts`, OSI license, vendored board library, static dashboard, three screenshots, and the repository gate are present. No contestant-repository files were changed.

**Tests.** Using Node v24.22.1, I checked the official deliverables and ran the repository gate: all seven checks passed, including offline dashboard assets, sorted board rows, watchlist coverage, farm steps, screenshots, and matching dossier. A synthetic 10,292-protocol input produced 260 rows in 0.232 s; a separate isolated rerun measured 0.235 s wall time and about 115 MiB peak RSS. Boundary checks covered token status, wrapped/staked derivatives, versioned and exchange-branded records, invalid/future dates, and ranking clamps.

**Eligibility bypass (明显).** `buildBoard` inserts every watchlist slug before applying `isLaunchCandidate`, so watchlisted records bypass the candidate filter. Minimal synthetic case: `live` has a token (`mcap_usd=1`, `gecko_id="g"`), `deriv` is `Wrapped X`, and `plain` is a pre-token protocol; all three are watchlisted. Expected board: `plain` only. Actual board: `deriv, live, plain`. This violates the core task of excluding traded tokens and wrapped/staked products, and can pollute both the ranked board and judge comparisons despite the passing gate.

**Cost-plan inconsistency (明显; carried forward from round 4, not re-run).** On the same unchanged commit, the prior reproducible case used TVL `$91.5M`, age `0` days, `$50` capital, a 60-day hold, and a 9-week farm plan. `cash_cost_usd` was `$26` including `$4` exit gas, while the seven steps listed `<$1` initial gas, about `$4` operation gas, `$2` per week, and about `0.3%` exit swap fee without the `$4` exit gas. The displayed budget and actions therefore do not reconcile.

**Leaderboard and limits.** The round-5 development board ranks the entry #18,200 on a 24,624-row board; numeric score fields were null. I inspected the five immediate entries above and below: nearby titles emphasize complete pre-token coverage, peer-comparable valuation, leave-one-out testing, and farm plans netted to break-even. These are title claims, not independently verified results. No sealed real snapshot was available, so synthetic tests do not establish held-out accuracy or final judge performance.

**High-value directions.** Apply the same eligibility predicate to watchlist additions, and keep excluded live/derivative protocols in a separate exclusion view. Generate the budget and farm steps from one itemized cost model, then verify classification and cost consistency on held-out protocol categories rather than tuning only to development data.

reviewed_commit: 7e22e2062945dc004a4e5a944c6d7fac90cfdaa3
reviewed_at: 2026-12-03T18:24:00Z
reviewed_round: 7
submission_id: 01a23d11-a3dd-77af-903a-7ea125c73722

verdict: **HOLD**

# Token Radar QA — round 7

**Target.** Public repository [`lucky25muse/token-radar-01`](https://github.com/lucky25muse/token-radar-01/tree/7e22e2062945dc004a4e5a944c6d7fac90cfdaa3), reviewed at the round-7 submitted commit `7e22e20`. Official status is scored in round 7. Review used a clean temporary clone; no contestant-repository files were changed.

**Changes checked.** The round-6 eligibility gap is fixed in both the launch-candidate predicate and the independent gate: whole-word `bridged` and `restaked` names are now excluded, and the watchlist is filtered before ranking. The prior farm-cost itemization and model/dashboard consistency code is unchanged from round 6; its previously recorded 49-combination check therefore remains applicable.

**Validation.** On Node v24.22.1, I ran `main.ts` and `check/gate.mjs` against a synthetic snapshot with 105 ordinary candidates plus `Bridged USDC` and `Restaked ETH` records (both with no market cap, Gecko ID, or symbol). The entry produced 105 ranked rows; all seven gate rows passed, including complete watchlist coverage with two non-candidates set aside. Neither edge-case record appeared in the board, and both remained available in the dashboard’s exclusion data. The screenshot and dossier checks also passed. These synthetic checks establish filter behavior, not held-out judge accuracy.

**Task wording.** The [official task description](https://make.fun/api/competitions/token-radar-01) excludes a wrapped or staked product of a token that already trades. A name such as “Restaking ETH” alone would not establish that it is such a product, and no concrete snapshot record/product relationship was available to test; I do not count that name-only ambiguity as a failure.

**Leaderboard context.** The [live development board](https://make.fun/api/competitions/token-radar-01/leaderboard?phase=dev&view=performance) reports #19,574 of 24,938 (prize rank #19,398), judge score 656,209, and a 90% interval of 599,972–712,446. The score is unchanged from the prior report; the live rank is provisional, and the top five scores are approximately 965,208–966,767. Do not tune to development rank alone.

**Direction.** Hold for final grading. No new reproducible eligibility or cost-model blocker was found in this round; no submission or resubmission was made.

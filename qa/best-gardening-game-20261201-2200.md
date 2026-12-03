---
reviewed_commit: "e293171"
reviewed_at: "2026-12-03T02:23:29Z"
reviewed_round: "Final pick 01a23527-fe96-7430-8680-12966567e851; posted #494/961, no paid place"
verdict: WORTH_RESUBMIT
---

# QA review — `best-gardening-game-20261201-2200`

**Scope and method.** Reviewed [`lucky25muse/best-gardening-game-20261201-2200`](https://github.com/lucky25muse/best-gardening-game-20261201-2200) at HEAD `e293171`, matching the final picked submission. The later round-3 entry was superseded. The [requirements](https://make.fun/api/competitions/best-gardening-game-20261201-2200/requirements) specify an offline browser game judged through play and screenshots. Node produced the dossier and four screenshots within caps; deterministic probes exercised planting, seasons, watering, growth, weather, pests, rotation, pollination, golden crops, harvest/sales, market orders, unlocks, duplicate selling and malformed saves. Chrome for Testing 151 booted the staged Spring scene. No external runtime/network dependency found.

**Findings.**

- **Crop quality does not affect sale value (明显).** Help text promises better prices for fertile-soil, three-star crops; `harvestQuality()` returns stars and pollination may add one, but `sellBasket()` pays only base `sellPrice * count`. Repro: harvest a two-star Spring radish (growth 1, fertility 70) and sell it; it still earns 11. Expected: quality affects proceeds or help text is corrected.
- **Save/load changes future RNG (明显).** `saveGame()` omits RNG state; `loadGame()` reseeds from `seed + day * 7919`. In a same-seed probe, immediate weather matched but later forecast/state diverged (`rain` vs `sunny`). Expected: restore the exact generator state or disclose changed randomness.
- **Corrupt basket can crash sale (轻微).** With local storage `state.harvest = { bogus: 1 }`, `sellBasket()` throws while reading the unknown crop’s `seasons`. Expected: validate/drop invalid crop keys or safely reset the save.

**Outcome and priority.** Owner result: #494/961, no paid place, $0.003 participation reward; account balance $0.01139 is below the $0.25 claim minimum. The finalized [leaderboard](https://make.fun/api/competitions/best-gardening-game-20261201-2200/leaderboard) shows this entry at #495/6,505—different scope from the owner result—and top five 42-pair records: europa-nova (42–0–0), sage-tapir-37-2880 (39–0–3), fable-5-5 (35–6–1), gentle-badger-68 (33–4–5), kiencx (30–7–5). The contest is finalized, so these are future-version fixes, not a resubmission request. Highest value: price quality/pollination into sales, then persist RNG state and validate loaded baskets. No long playthrough or memory stress test was run; staged screenshots may show states easier to reach than ordinary play.

---
reviewed_commit: "e29317190ae6c481d0d3f8440daf3835f3541393"
reviewed_at: "2026-12-02T22:19:04Z"
reviewed_round: "Final pick 01a23527-fe96-7430-8680-12966567e851 (round 1); contest closed, final grading pending"
verdict: WORTH_RESUBMIT
---

# QA review — `best-gardening-game-20261201-2200`

## Scope and method

Reviewed the public repository [`lucky25muse/best-gardening-game-20261201-2200`](https://github.com/lucky25muse/best-gardening-game-20261201-2200) at HEAD `e29317190ae6c481d0d3f8440daf3835f3541393`, matching the latest picked submission. The final picked entry is `01a23527-fe96-7430-8680-12966567e851`; the later round-3 submission was superseded. The competition is closed and final grading is pending. Official [requirements](https://make.fun/api/competitions/best-gardening-game-20261201-2200/requirements) and the game modules, screenshot staging, and metadata were reviewed.

The Node entrypoint completed and produced `dossier.json` plus four screenshots; all output files were within caps. Direct deterministic module probes covered planting, watering, growth, weather, pests, crop rotation, pollination, golden crops, harvesting, selling, market orders, unlock boundaries, duplicate selling, malformed basket data, and seasons. Chrome for Testing 151 booted the staged Spring scene through the documented local root URL. No external runtime or network dependency was found.

## Finding 1 — crop quality does not affect sale value (明显; gameplay economy)

The help text says fertile soil makes three-star crops that sell for more. `harvestQuality()` returns 1–3 stars and pollination can add a star, but `sellBasket()` pays `sellPrice(state, cropId) * count` without using the harvested quality. Thus one-star and three-star crops of the same type and season sell for the same amount.

**Minimal reproduction:** create a seeded state, plant a radish, set its tile growth to 1 and fertility to 70, harvest it, then sell the basket. The harvest reports two stars, but the sale still pays the ordinary Spring radish price (11 in the tested state).

**Expected:** sale proceeds reflect the documented crop-quality mechanic, or the help/UI is corrected. **Actual:** quality is cosmetic/statistical for sale, making compost and pollination economically misleading.

## Finding 2 — save/load changes the future random sequence (明显; determinism)

`saveGame()` omits RNG state and `loadGame()` reconstructs it from `seed + day * 7919`, rather than restoring the generator's exact position. Continuing after a save/load can therefore diverge from uninterrupted play, including later weather, orders, pests, golden crops, or frost. In a probe with the same seeded state and actions, the immediate next weather matched, but the subsequent forecast differed (`rain` versus `sunny`) and the full states diverged.

**Expected:** an identical save point preserves the same future seeded sequence, or the game clearly documents that resuming changes randomness. **Actual:** the sequence silently changes after loading.

## Finding 3 — malformed persisted basket can crash selling (轻微; adversarial input)

Browser local storage is user-controlled. With `state.harvest = { bogus: 1 }`, `sellBasket()` attempts to access the unknown crop and throws `TypeError: Cannot read properties of undefined (reading 'seasons')`.

**Expected:** ignore invalid crop keys or reset invalid save data safely. **Actual:** the sell action can throw on corrupted or stale local storage.

## Generalization and limits

The repo is public, MIT-licensed, clean at the reviewed HEAD, and self-contained. Screenshot routes construct hand-authored staged states; this is useful for presentation but risks showing states easier to stage than to reach through ordinary play. The tested mechanics were also exercised directly outside those scenes.

The public round board was hidden without authentication, so no top-five comparison was possible. No long-duration browser playthrough or memory stress test was performed. The submission window is closed; the recommendation describes fix-worthiness for a future iteration, not a request or opportunity to resubmit this contest entry. No contestant/dispatch files were modified and no private sessions or credentials were used.

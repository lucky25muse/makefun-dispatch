---
reviewed_commit: "5a85b0a59370a86602a6529f30f2e6fb1dd466c4"
reviewed_at: "2026-12-03T09:34:45Z"
reviewed_round: "Round 4 submission 01a23b2e; round-3 judgment pending; score/rank not yet visible"
verdict: HOLD
---

# Apex Serpent GP — read-only QA

Reviewed [`lucky25muse/best-racing-game-20261202-2000`](https://github.com/lucky25muse/best-racing-game-20261202-2000) at current HEAD `5a85b0a`; temporary clone remained clean. The active submission is `01a23b2e-bcf5-76db-8362-edc4ce0c6efe`; official status says wait for the next blind-round result, with no score or rank visible yet. Top-five comparison is therefore unavailable.

**Tests.** `node game/test/steer.test.mjs` and `node game/test/classes.test.mjs` both passed (75 ms and 248 ms). An independent matrix ran 10 full races across both tracks and seeds 0, 1, 2, 2³¹−1 and 2³²−1; state remained finite and overtaking checks passed. Matrix: 658 ms, peak RSS 48.7 MiB. Malformed-option probes also passed except the finding below.

**Low-severity inconsistency.** `createCar(0, 0, 0, undefined)` reports class ID `wing` but assigns neutral class multipliers. Expected: class ID and stats resolve to the same Wing definition. Nonempty unknown strings correctly fall back to Wing; ordinary `createWorld` play supplies a resolved class, so this does not affect normal UI play or current scoring.

**Direction.** Normalize the class once and derive both stored ID and stats from that resolved class; add assertions for `undefined`, `null`, and empty-string inputs. No reproducible gameplay or performance defect justifies resubmission under the current policy; keep HOLD pending the official result.

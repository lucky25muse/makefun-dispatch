---
slug: rubiks-cube-solver-01-run-20261206
repository: lucky25muse/rubiks-cube-solver-01-run-20261206
repo_url: https://github.com/lucky25muse/rubiks-cube-solver-01-run-20261206
reviewed_commit: 2c60cf06095d6d223e4c979755160797f5a63fe9
reviewed_at: 2026-12-06T09:20:00Z
reviewed_round: "Resubmit #1 (submission 01a24a83) dev grading under way, board built 09:05Z, entry not yet ranked; top 838,982"
verdict: HOLD
---

# Rubik's Cube Solver run 20261206 — read-only QA (resubmit #1 re-review)

**Target.** Re-review after resubmit #1 (submission `01a24a83`, new HEAD `2c60cf06095d6d223e4c979755160797f5a63fe9`, NODE_BUDGET 12M → 20M). Dev grading under way; board built 09:05:21Z with the new submission listed but not yet ranked (top 838,982). Final window opens 2026-12-08T00:10Z.

## Verdict: HOLD

Resubmit is safe and reproduces its claimed gain. The change is a single constant, the §8 guarantee survives a stress-forced fallback, and the kit grader reproduces 667,388 — matching the tuning result recorded in ENTERED.md. No compliance concern.

## What was tested (all on 2c60cf0)

- **Diff scope.** Full diff `998f16e..2c60cf0` touches only the `NODE_BUDGET` constant in `main.ts` (12M → 20M). Fallback and replay-verification logic untouched.
- **Full practice set at 20M.** Exit 0, 6.36 s total against the 60 s box; all 10 answers valid on replay. Note for future runs: replay must go through `parseMoves` on the string before `apply` — applying the raw string reports INVALID, a checker-usage artifact, not an entry defect.
- **Kit grader reproduction.** `grade-local` on the resubmitted output: **score 667,388, passed 1, answered 10/10** — exactly the tuning result recorded in ENTERED.md (12M baseline was 649,939).
- **§8 guarantee under forced fallback.** Temporary copy with `NODE_BUDGET` set to 50: all 10 cases still produced legal answers via the `first:true` fallback (lengths 20–22). The guaranteed path is intact at any budget.
- **Determinism.** Two independent full runs produce byte-identical outputs (`diff -r` clean).
- **Hygiene.** No hardcoded answers, no network calls, no secrets (scan clean). `owner.json` present under `.makefun/`.

## Watch items (not blockers)

- **Ranking not yet visible.** New submission is `listed=true` but has no rank/score yet; confirm it lands near 667,388 once the board rebuilds.
- **GitHub API unverified this round.** About/topics check could not run (API rate-limited from this network); repo metadata was last verified on the original review and the diff adds no metadata changes.
- **Resubmit budget.** One of the allowed improvement resubmits is now used; remaining resubmits should be reserved for genuine defects.

## Next checkpoint

Final scored set result due 2026-12-08T00:10Z; confirm final outcome and that the ranked score matches the reproduced 667,388.

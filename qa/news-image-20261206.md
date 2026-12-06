---
slug: news-image-20261206
repository: lucky25muse/news-image-20261206
repo_url: https://github.com/lucky25muse/news-image-20261206
reviewed_commit: 339ed7312484bf5c304d9f087d957ed188b03ce6
reviewed_at: 2026-12-06T07:10:00Z
reviewed_round: "Dev round; score 978757, rank 142/6403; no final outcome"
verdict: BLOCKER
---

# News Image Dec 6 — read-only QA

**Target.** Public $100 entry; clean clone confirms public HEAD `339ed7312484bf5c304d9f087d957ed188b03ce6`. Dev leaderboard **#142/6,403**, judge **978,757** (90% interval 973,850–983,664; valid=1). Top 992,524. Closes 2026-12-08 00:00 UTC.

## Blocker: wrong edition date (absorbed by the planned rebuild)

The bounty title is the requirement: **"Sum up 6 December's world news in one image"** (`GET /api/competitions/news-image-20261206`, `competition.title`). v1 is a **"Saturday, 5 December 2026"** front page — the README dates all twelve stories to Dec 5, and the masthead says Saturday 5 December. Expected 6 December; actual 5 December. **Severity: blocker on this commit.**

This is the same pattern as news-image-20261205 (v1 one day early, fixed by a rebuild). The team's plan — rebuild with 6 December news on 2026-12-07 09:00 CST, latest commit wins under Force_Last — absorbs this blocker **if and only if the rebuild actually ships 6 December stories**. Action: confirm the rebuilt edition's masthead and every story date say 6 December 2026 before the close.

## Evaluation and limits

Entrypoint `main.py` copies `art/entry.png` with the standard library only; Pillow is build-time; deterministic. `owner.json` wallet matches the team's registered address. Repo About/homepage/topics/makefun/LICENSE all present.

**Source spot-check (3 of 12 verified live from this sandbox):** PMO Singapore (HTTP 200), SwimSwam Day 5 recap (200), Dayoo Fujian fire (200). Reuters and WAMC URLs return connection failures from this sandbox — consistent with datacenter-IP blocking, not evidence the links are dead; treat as unverified, not fabricated.

## Improvements

1. Ship the 2026-12-07 rebuild with verified 6 December stories; align masthead, README, and image dates.
2. Keep the source-URL list in the README — it held up under spot-checking and helps any judge review.

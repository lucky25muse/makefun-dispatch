---
reviewed_commit: "50ded4b2e9b00a73a82653e127d65046f655f038"
reviewed_at: "2026-12-04T10:30:03Z"
reviewed_round: "Round 2, dev phase; submission 01a23ea1-7262-7730-81d7-86a215a0b444; entries close 2026-12-05T00:00:00Z; result due 2026-12-19T08:00:00Z"
verdict: BLOCKER
---

# News Image Dec 3 — read-only QA

**Target.** [`lucky25muse/news-image-20261203`](https://github.com/lucky25muse/news-image-20261203), commit `50ded4b2e9b00a73a82653e127d65046f655f038`. The [brief](https://make.fun/bounty/news-image-20261203) requires each story to have happened or first been reported on Dec. 3, 2026.

**Method and result.** Visually inspected the committed 1024×1024 image and checked each of its ten visible tiles against date-stamped primary or reputable sources. No executable test or runtime score applies to this static image. One tile is a blocker; the other nine are materially supported and date-eligible, with minor qualifications.

**Blocker — China AI/PMI tile.**

- **Minimal case:** The combined tile pairs a claim that China's core AI industry exceeded ¥1.2 trillion with the November services PMI figure of 51.4.
- **Expected:** Every item in the tile meets the brief's Dec. 3 event/first-report date rule.
- **Actual:** The core-AI figure was publicly reported on Dec. 2 by [China Science and Technology Daily/CCTV](https://www.stdaily.com/web/gdxw/2026-12/02/content_622778.html), and repeated that day by [China Daily Asia/Xinhua](https://www.chinadailyasia.com/article/643613). The PMI figure was released Dec. 3 by [S&P Global/RatingDog](https://www.pmi.spglobal.com/Public/Home/PressRelease/df67e258fe5340528bc44af4d9e26737). The fresh PMI does not make the earlier AI claim date-eligible.
- **Severity:** BLOCKER — the composite tile violates the image's stated date rule.

**Recommendation.** Remove or separate the Dec. 2 AI claim, or replace it with a claim verified as first reported on Dec. 3. Check each discrete claim's date before combining stories in future date-constrained image entries; a fresh adjacent statistic does not cure a stale item.

This review and report are read-only with respect to the contestant repository and submission.

reviewed_commit: `91479232d3598881817163cd2a9090ec7447bb81`
reviewed_at: `2026-12-05T00:44:58Z`
reviewed_round: `dev`
verdict: `BLOCKER`

# Read-only QA: news-image-20261205

## Finding: the submitted edition is dated a day too early

The official task is [“Sum up 5 December's world news in one image”](https://make.fun/bounty/news-image-20261205). The reviewed commit presents a **Friday, 4 December 2026** edition instead. The mismatch is explicit in the [README title and edition description](https://github.com/lucky25muse/news-image-20261205/blob/91479232d3598881817163cd2a9090ec7447bb81/README.md#L1-L14), the [renderer’s declared date](https://github.com/lucky25muse/news-image-20261205/blob/91479232d3598881817163cd2a9090ec7447bb81/art/make_image.py#L2-L12), and the image masthead/footer date rendered by that file. The README says the current v1 is a Dec 4 edition and that a Dec 5-news rebuild is planned for Dec 6; a future plan does not change the current submitted artifact.

**Minimal reproduction:** Read the official task date, then inspect the committed README/renderer and run `python3 main.py`. Expected: an image summarizing Dec 5 news. Actual: the entrypoint copies `art/entry.png`, whose masthead/footer say “Friday, 4 December 2026”; the README says all twelve stories happened or were first reported on Dec 4. **Severity: critical for date compliance.**

## Content/date checks

The twelve stories were checked against their cited primary or independent sources. Most are real, but the evidence dates them to Dec 4, not Dec 5; some also need clearer event-date versus publication-date wording.

| Story | Fact-check result | Source |
|---|---|---|
| November payrolls | BLS release was published Dec 4; it reports payrolls essentially unchanged and 4.0% unemployment. | [BLS](https://www.bls.gov/news.release/archives/empsit_12042026.htm) |
| Yoon sentence | 30 years reduced to 23 by the appeals court on Dec 4. | [Reuters](https://www.reuters.com/world/asia-pacific/south-korea-court-reduces-yoons-jail-sentence-north-korea-drone-case-23-years-2026-12-04/) |
| Bitcoin | The Dec 4 fall below $50,000 is supported; the exact `$48,688` claim is not corroborated by the checked sources, which give different levels/comparisons. | [WSJ](https://www.wsj.com/finance/currencies/bitcoin-falls-on-mounting-encryption-security-concerns-cdb50de3), [Anadolu Agency](https://www.aa.com.tr/en/economy/world-s-2nd-largest-corporate-bitcoin-holder-may-sell-about-15-of-its-holdings/4147900) |
| Bolton sentence | DOJ confirms the six-month sentence and $2.25m fine on Dec 4. | [U.S. DOJ](https://www.justice.gov/opa/pr/former-u-s-national-security-advisor-john-r-bolton-ii-sentenced-violating-espionage-act) |
| Beirut attack | Three soldiers were injured; the attack occurred late Dec 3, while the army statement and reporting were Dec 4. | [Anadolu Agency](https://www.aa.com.tr/en/world/3-lebanese-soldiers-injured-in-attack-near-beirut-airport-amid-hezbollah-protests/4147510), [SANA](https://sana.sy/en/middle-east/2364463/) |
| Alleged call transcript | Dec 4 diplomatic dispute is supported; Reuters says it could not verify the transcript’s authenticity or provenance. | [Reuters](https://www.reuters.com/world/europe/russia-trades-barbs-diplomatic-summons-with-uk-and-france-over-alleged-call-2026-12-04/) |
| Abby Choi case | Guilty verdicts and life sentences were reported Dec 4. | [Reuters](https://www.reuters.com/world/china/hong-kong-court-finds-three-guilty-models-gruesome-murder-2026-12-04/), [The Guardian/AP](https://www.theguardian.com/world/2026/dec/04/hong-kong-court-finds-ex-husband-and-in-laws-guilty-of-influencer-abby-chois) |
| Kim Jong Un’s return | He returned from China on Friday, Dec 4. | [Reuters](https://www.reuters.com/world/china/north-koreas-kim-says-china-visit-advanced-ties-new-stage-returns-home-2026-12-03/), [Mainichi/Kyodo](https://mainichi.jp/english/articles/20261204/p2g/00m/0in/009000c) |
| OpenAI revenue | WSJ’s Dec 4 UTC report concerns November annualized revenue, not a Dec 5 event. | [WSJ](https://www.wsj.com/tech/ai/anthropic-ipo-openai-funding-a98add56) |
| Chinese AI IPO plans | Reuters published Dec 4; the reported suspensions followed an investigation announced Nov 24. | [Reuters](https://www.reuters.com/world/china/chinese-ai-firms-halt-ipo-plans-after-shanghai-party-chiefs-downfall-sources-say-2026-12-04/) |
| Coetze world record | Official results put the 22.02 world-record swim on Dec 4. | [World Aquatics](https://www.worldaquatics.com/competitions/5052/world-aquatics-swimming-championships-25m-2026/results?event=0763f1f7-b26a-4347-9e8a-8e4046d398d1&unit=final) |
| Woolworths breach | The company’s disclosure of the 14m-record incident was Dec 4; a later report appeared Dec 5. | [Reuters](https://www.reuters.com/world/asia-pacific/woolworths-says-cyber-incident-exposed-database-14-million-member-records-2026-12-04/), [ABC News](https://www.abc.net.au/news/2026-12-05/woolworths-warns-of-scam-attacks-after-customers-data-leaked/107465300) |

## Reproduction and score context

The public entrypoint is standard-library-only and copies the committed PNG unchanged. Running it into a temporary output directory reproduced `art/entry.png` byte-for-byte: 426,815 bytes, SHA-256 `748ebb54338f1ddf594b195a2c2d30a800aafd66f560472465a0dff3b45636d7`. The image is a legible 1024×1024 one-page infographic; this is not a rendering/reproducibility defect.

The current development leaderboard row is overall/prize rank **19**, score **979654**, with 919 placed entries in the exact snapshot. It is a dev result, not a final placement. The top-five images and repositories are withheld, so no comparative visual-quality conclusion is made.

## Recommendation and generalization

Replace the current content with an actually rebuilt Dec 5 edition, update the visible date and README, and recheck the sources before the Dec 7 00:00Z cutoff. Correct or qualify the Bitcoin amount and explicitly distinguish occurrence dates from report/publication dates (notably Beirut, OpenAI, and the Chinese IPO plans). Do not infer that publication on Dec 5 makes an earlier event a Dec 5 event; keep that distinction explicit when selecting stories for future editions.

---
reviewed_commit: "a7f932e6208ee86d19a4ea636a1d77fef5db797b"
reviewed_at: "2026-12-09T16:45:43Z"
reviewed_round: "Round 1 scored; exact dev row #1,590/6,587 overall (#1,528 prize); score and trading metrics unchanged; status next step is wait until 2026-12-11T12:00:00Z."
verdict: HOLD
---

# BTC Ledger: Trade 3 Assets — read-only QA

**Target.** Competition slug `u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4`, submission `01a24257-1e79-731a-98f2-e5221df10b0a`, authorized private source-bundle snapshot `a7f932e6208ee86d19a4ea636a1d77fef5db797b` (no public contestant repository). The $50 bounty qualifies for QA. Official status shows 27 checks passed, 0 failed, 3 skipped. The source bundle was not modified.

**Requirements and I/O.** The published kit covers 288 fifteen-minute steps, with candle lines in fixed ETH→SOL→RAY order; each input line requires exactly one JSON action in lockstep. The strategy reads close prices and tracks pending fills against the next candle open. The reviewed source imports no external packages and contains no network, filesystem, wall-clock, or random calls. Official limits are 300 seconds, 1 CPU, 512 MB, 64 processes, 64 KiB per input line, and 1 MiB stderr.

**Official local replay.** `grade-local` ran on a separate clean copy, with an empty temporary HOME and scrubbed environment. Docker was unavailable, so the process driver ran unisolated on Node 24.22.1; source was inspected first. The server grader identifies Node 26.13.1, which changes the result hash but not the entry’s score. The run was valid and reproduced twice. It processed 864 lines with 0 rejected decisions and matched the official row exactly: score 1,054,375,555,056; final BTC 1,080,864,236,575; drawdown 24,506 ppm; 3 trades.

**Synthetic boundaries and performance.** Eight malformed/protocol cases produced eight outputs; malformed lines were held. A 291-line smoke run took 0.099–0.124 s with 67.5 MB peak child RSS, well within kit limits. Reordering same-timestamp inputs outside the published ETH→SOL→RAY contract changed one RAY action; this is not a contract failure. At leaderboard build 2026-12-09T16:43:31.401Z, the entry ranks #1,590 overall / #1,528 prize among 6,587 placed entries, down from #707 / #705 of 2,697 at the prior review; the score and trading metrics remain unchanged. Top-five scores are 1,400,785,363,587–1,429,528,558,583, with 45–61 trades and 5,312–6,668 ppm drawdown. Its score is 24.73% below fifth place, with only 3 trades and higher drawdown.

**Metadata, overfit risk, and directions.** The submitted source carries an MIT license and matching freshness metadata. Its fixed 33% weights, 24-hour SMA, 5% exit / 2% re-entry bands, and two-asset breadth trigger are strategy parameters, not dataset constants; however, the three-day practice window is too short to validate them out of sample. First, compare faster but risk-bounded signals and position sizing across temporal walk-forward splits, retaining only improvements that survive unseen windows. Second, test global risk breadth using a fully completed prior step, including valid missing-candle cases; avoid tuning solely to the single practice window. No reproducible correctness failure or verified improvement supports resubmission yet.

No tests were rerun during this standings-only refresh; the HOLD verdict and source-based QA findings are unchanged.

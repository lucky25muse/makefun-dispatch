---
reviewed_commit: "83ec1f9632580113666805944e3108e28c079fb3"
reviewed_at: "2026-12-03T03:12:40Z"
reviewed_round: "Current submission 01a239d1-0388-746c-a912-77e26c419d3c; next blind judging cutoff 2026-12-03T08:00Z. Latest published result: submission 01a2389a-956e-762c-b2a6-180e12947014 ranked #281/4,221, score 670885."
verdict: HOLD
---

# Apex Serpent GP — read-only QA

**Target and round.** Public repo [`lucky25muse/best-racing-game-20261202-2000`](https://github.com/lucky25muse/best-racing-game-20261202-2000), HEAD `83ec1f9`, replacing the prior review at `8361f1a`. The account snapshot labels the latest submission `scored` / round 3, but its explicit next step says no blind round has judged it; [`/rounds`](https://make.fun/api/competitions/best-racing-game-20261202-2000/rounds) confirms it counts from blind round 2 (cutoff 08:00Z). Only round 1 is published: earlier submission `01a2389a` ranked #281/4,221 at 670,885. Overall board remains hidden; the API exposes five neighbors above #281: #276 671,636; #277 671,480; #278 671,467; #279 671,167; #280 671,060.

**Validation.** Both repository suites passed: `node game/test/steer.test.mjs` (keyboard/mouse/touch steering and focus/pointer resets) and `node game/test/classes.test.mjs` (class trade-offs, both circuits, full AI races). An 18-case matrix covered all 3 classes × 2 tracks × seeds 0, 1 and 2³²−1; every car finished with finite state and field spread 3.30–4.367s. Replaying max-seed Luna Bay/Bruiser produced identical result fields. Selector wrap and unknown-ID fallbacks passed. Matrix: 1.31s wall, 81 MB peak RSS. Headless Chrome exercised C/T selection, Enter to start, W-driven frame changes and `?shot=drift&seed=7`; screenshot mode reached `__shotReady` with no uncaught or console errors. The Node 24.22.1 dossier build passed twice with byte-identical output (21 files, 1,076,622 bytes; 16 game files and four JPEGs, all below dossier caps), in 0.19s and about 94 MB peak RSS. Shipped game files contain no external network calls; JS syntax checks passed. Four 1280×800 screenshots clearly show the circuits, cars, lap/speed HUD, start grid and class/track selection.

**Finding and follow-ups.** No reproducible correctness, build, boundary, determinism or performance defect found; keep the entry on hold pending the scheduled result. For future hardening, add a browser regression for Enter/start and C/T selection, and release pointer-held controls on `lostpointercapture` as well as `pointercancel`/blur/visibility changes, then exercise multi-touch and tab-switch recovery. This QA was read-only: no contestant files or submissions were changed.

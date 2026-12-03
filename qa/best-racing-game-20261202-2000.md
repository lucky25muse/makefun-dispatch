---
reviewed_commit: "83ec1f9632580113666805944e3108e28c079fb3"
reviewed_at: "2026-12-03T08:12:30Z"
reviewed_round: "Round 2/4 — submission 01a239d1-0388-746c-a912-77e26c419d3c; #643/5,516, score 562,534"
verdict: HOLD
---

# Apex Serpent GP — read-only QA

**Round update.** Round 2 was judged at 08:08Z: #643/5,516 with a 562,534 judge score. The hidden board exposes five neighbors each way: #638–#642 scored 562,621–563,332; #644–#648 scored 561,718–562,322. The public repo remains at reviewed HEAD `83ec1f9`; no contestant files or submissions were changed.

**Validation.** `node game/test/steer.test.mjs` and `node game/test/classes.test.mjs` pass. A fresh 30-case matrix covered both tracks × three classes × seeds 0, 1, 2, 2³¹−1 and 2³²−1: all fields finished with finite state, and race-time spread stayed 3.30–4.367s. The matrix took 1.84s total (122ms slowest case; 92MiB peak RSS). Selector wraparound and unknown-track fallbacks also passed.

**Finding.** Low-severity metadata mismatch: `createWorld(0, {trackId: 'not-a-track', playerClass: 'not-a-class'})` correctly falls back to Serpent and Wing stats, but keeps `car.classId` as `not-a-class`; the HUD class badge therefore shows “N” although the car behaves and renders as a Wing. The normal UI supplies a valid class through `classAt()`, so this does not affect ordinary play or scoring.

**Follow-ups.** Normalize the stored player class to the fallback ID (or validate the option) and add a regression for malformed world options. Separately, add browser coverage for Enter/selection and `lostpointercapture`/multi-touch recovery. No reproducible gameplay, accuracy, or performance defect was found that warrants another submission; hidden-round score changes alone are not evidence of a code regression.

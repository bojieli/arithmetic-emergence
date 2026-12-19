# R500 — Changing vacuum, Cartesian pilot

The tangent launch differentiates a static rescaling and omits the radial phase term. For H=±.001, t=50–90, N=256 h=1 dt=.05, the odd timing residuals for uniform .39459, mixed .39459 and mixed .407 are +900, +525 and +161 ppm of the rest rate. These are 1.29%, .75% and .23% of the nominal 7% rolling signal. The uniform profile misses the 1% target even at this preliminary stage. A static scale argument alone cannot predict this preparation to that accuracy. Independent radial R501 tests identify the missing first-order data. The fully transformed finite-background control has different exterior curvature.

Use sh collect.sh for paired results. The first entry in each array uses the vector phase, the second a single component. Odd and even are half the difference and half the sum of the signed residuals at opposite slopes. The endRad values are the two signed cumulative phase errors. The finer, half-amplitude and phase-shifted runs finished on cloudml4 and cloudml5. Scripts live under /public-tools/r494 on each host.

## Completed 93 Cartesian runs

Three families, each with three rest controls, 16 runs for bare and tangent combined and 12 shifted launches. On the 50–90 interval, H=±.001 and h=1 dt=.05, adding the initial radial time shift Hr²/2 changes the following residuals. Entries are ppm of the rest rate.

| Preparation | Odd bare | Odd tangent | Odd shifted | Even shifted |
|---|---:|---:|---:|---:|
| Uniform .39459 | 891.3 | 900.3 | 1.75 | −36.19 |
| Mixed .39459 | 509.7 | 525.1 | 1.26 | −18.12 |
| Mixed .407 | 140.0 | 160.9 | 1.60 | −.25 |

The late odd shifted residual is below 0.003% of the 7% change in all three. At h=.75 dt=.025 on the shorter 10–50 window, shifted odd residuals are .703, .052 and .053 ppm. The bare and tangent discrepancies persist after refinement. A shift determined by the conformal transformation transfers across three different profiles. It is part of the preparation, so the universal criterion across preparations fails. At finite H an even error remains. These tests presume the wave equation with three physical dimensions. See R501 for an independent exact first variation, evolution through 300 and a distinct exterior control.

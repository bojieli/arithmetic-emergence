# R885 | Adiabatic pulse-duration response

The response is nonmonotonic. Extending the pulse suppresses the selected breathing harmonic near transform zeros, while intermediate durations can increase both ringdown and carrier shift. This is a finite-frequency response of the prepared receiver, not evidence for a universal zero-frequency drift.

The pulse is a difference of quintic transitions with depth 0.0031655. The first edge begins at t=270. Parameter s multiplies transition width and edge separation, so the area is approximately 0.37986s. The R858 radial curvature equation is evolved locally on CPU with 65 exact symmetry classes. Main records use h=4, dt=.125, and a 5400-unit window starting 120 units after each pulse.

## Main M frequency shifts

| s | breathing cycles 180s/P | carrier ppm | ring amplitude | phase intercept |
|---:|---:|---:|---:|---:|
| 1 | .256 | +1.45 | 3066 | +555 |
| 2 | .51 | +5.60 | 5102 | +969 |
| 4 | 1.02 | +1.63 | 4747 | +1303 |
| 8 | 2.05 | +1.06 | 3862 | +172 |
| 12 | 3.07 | −.012 | 370 | −1901 |
| 16 | 4.09 | −.096 | 894 | −1384 |
| 24 | 6.14 | −.032 | 79 | −388 |
| 32 | 8.18 | +.017 | 51 | −159 |
| 48 | 12.27 | −.020 | 18 | −5 |
| 64 | 16.36 | +.003 | 8 | −41 |

P has corresponding near-zero responses at s=12–16 and s=24–32. W peaks later and has a smaller baseline response. The [tables](tables.md) and score.csv contain linear results for W, M and P, including per-area responses. Finite-amplitude results are in finite.txt.

A smooth transform predicts the main notches. If X has Beta(3,3) density 30X²(1−X)² on a transition, q=2π(60s)/P, and H is the transform of the pulse itself at the fixed breathing frequency, then scaling the s=1 complex ring coefficient by H(s)/H(1) gives relative complex errors of 3.5% for W, 3.6% for M and 3.7% for P over s=2…32. Near a zero, endpoint and numerical errors dominate.

## Stability

For s=32, h=2 and h=4 at dt=.125 give carrier shifts M +.01646 and +.01693 ppm, P −.07264 and −.08513, W +.10768 and +.11340. At h=4, dt=.0625 the values are M +.01721, P −.08700, W +.09483. For s=64, M is +.00275 at dt=.125 and +.00216 at dt=.0625, P −.01477 and −.01570. W changes from −.00300 to −.04377 near a numerical zero and its sign is unresolved. The s=96 W residual changes from +.03585 at dt=.125 to −.04878 at dt=.0625.

A gauge-transformed nonlinear radial check uses T±R=h(t±r), h'=1+b. The pulled-back equation has coefficient κ=(R/r)²/[h'(t+r)h'(t−r)]. Its s=1 carrier agrees with the untransformed R870 nonlinear trajectory within .008 ppm. The largest k2 perturbation ratio at s=64 is 0.00034. The gauge solver and both-sign finite records are in finite/.

The long-duration carrier response is therefore stable away from transform zeros and numerically inconclusive at very small residuals. Per-area ratios decrease strongly with s, but fixed pulse depth means this is not a weak-field limit.

## Interpretation and limits

The duration sweep supports an adiabatic finite-frequency model with resonant notches. A slow profile can leave a large integrated phase offset while producing almost no carrier shift. It does not establish a permanent asymptotic frequency change or a universal gravitational rate. The radial mean omits planar higher multipoles and recoil. Adjacent time samples are correlated, so the records are deterministic trajectories rather than independent replicates.

## Reproduction

Run bash launch.sh for the primary sweep, bash notches.sh for s=96 and transform-zero controls, bash finite.sh for both-sign nonlinear gauge records, and python score.py, harmonic.py, fscore.py or diagnose.py for summaries. All files remain local to this directory.

### Definitions and numerical checks

The pulse area is exactly −.37986s. The first edge starts at 270 and the final one ends at 270+180s. The table shows 180s/P, including both transitions. Ring amplitudes and phase intercepts are in microtime, derived by dividing phase by the mean isolated angular rate over the window. A linear trend plus two harmonics at the R858 breathing period P and P/2 separates the breathing amplitude from a secular component. The intercept is the fitted secular component extrapolated to the pulse end, excluding the common delay. The carrier rate is an independent Fourier-peak derivative. It can differ from the fitted trend substantially for short records. In particular M at s=64 shifts from +.00275 to −.00246 ppm when h is reduced to 2. Neither its residual sign nor W's is resolved.

With sinc(q)=sin(q)/q, the pulse transform up to an s-independent factor is s sinc(q) E[exp(−iq(X−1/2))] exp(−2πi(270+90s)/P). The quadrature code includes the half-interval Jacobian and correctly uses 15 at mapped nodes. At the first predicted zeros s=P/120 the remaining W, M and P rings are 63, 58 and 117 microtime. Exact cancellation is unsupported.

For a radial field F define Rχ=rF and h(0)=0. The 1+1 wave equation for rF gives the stated κ multiplying the cubic force of χ. The free incident field alone has χ=1. At the center, R/r→h′(t), T=h(t), so comparing at equal T removes the common time shift exactly. The entire launch support lies before the first edge. The h=2 check in verify.txt compares the complex projection of this transformed solution with the directly evolved nonlinear solution. At s=64 the h=4 original-sign W, M, P carrier shifts are −.00051, +.00400 and −.01554 ppm. The small perturbation ratio quoted above is from the linearized run. Run bash replay.sh to recompute all summaries and bash replay.sh full to regenerate simulations.

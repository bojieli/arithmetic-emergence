# A repeated counter can hide a strong transverse instability

## Claim under test

A packet sampled at the same effective flux 1/5 on a counter of length 5, 10 or 20 has identical classical evolution per sheet if its initial values repeat exactly. Does this make the equivalence robust to weak preparation errors? Here the answer depends on which additional harmonics the longer counter allows.

We used the round 47 clock on a 20 × 20 × 964 periodic spatial grid and p internal sites, with spatial spacings (1,1,1/4). X increments x, Y increments y and also z by x modulo p, W increments the axial index. The leapfrog update solves the semidiscrete equation

$$u_{tt}=\Delta_{X,Y}u+16\Delta_W u-u+0.1u\log\max(u^2,10^{-100}),$$

where each difference has unit coefficient before any explicit factor. Use samples t = 0 and −1/d, velocities centered from the update, and run until 1200. With $B=2\pi/5$, $R=x^2+y^2$, $b=\sqrt{0.01+B^2/4}$, $F=\sqrt{1.1+2b}$, $T=\gamma(t-vw)$ and $W=\gamma(w-vt)$, prepare

$$u=e^{-0.05(R+W^2)}q(T)+e^{-(bR+0.1W^2)/2}\left[\epsilon\cos(Bz+FT-Bxy/2)+\eta\cos(6\pi z/p+FT-Bxy/2)\right].$$

The carrier $q$ solves $q''=q(0.1\log q^2-1.3)$, $q(0)=1$, $q'(0)=0$ with the continuous extension at zero. It and the added side envelope are approximate launch data, with the side given the **same** spatial envelope and frequency as the main component. Use $\epsilon=0.01$ unless the tag is removed.

## Exact equivalence

Write $S$ for translation by one central site. The spatial differences and the pointwise force commute with S. The two-step recurrence preserves Fix($S^5$) by induction. On this subspace its quotient is precisely the p=5 recurrence for all three periods. This is a statement about arbitrary nonlinear trajectories and includes moving data. It does not imply transverse stability.

Define $P_5$ as averaging translations by multiples of 5, and $P_1$ as averaging all central translations. For $U=(u,\dot u)$ define leakage $L=\|(I-P_5)U\|^2$ and tag power $A=\|(I-P_1)U\|^2$, summed with measure $1/(4p)$ per vertex. Leakage is computed by direct residuals, avoiding subtraction of nearly equal norms. We count the **first sampled** strict threshold crossing at intervals of 5.

## Nonlinear results

For exact copies with $\eta=0$ generated via z modulo 5, L was exactly zero at all 241 samples for both speeds and all p. Eight per-sheet diagnostics including integrated energy, tag and main harmonic powers, and aperture powers differed from the p=5 case by at most $1.14\times10^{-13}$. The p=20 neutral-only field also maintained zero leakage.

| p | v | seed η | d | L > 0.0001 | L > 1 | L/A at 1200 |
|---|---|---|---|---|---|---|
| 20 | .4 | 1e−4 | 20 | 265 | 415 | 98.44% |
| 20 | .4 | 1e−6 | 20 | 415 | 560 | 94.51% |
| 20 | .4 | 1e−6 | 40 | 415 | 560 | 94.46% |
| 20 | .4 | 1e−6 | 80 | 415 | 565 | 94.73% |
| 20 | .4 | 1e−10 | 20 | 710 | 855 | 77.16% |
| 20 | .4 | 1e−14 | 20 | 945 | 1095 | 81.11% |
| 20 | .4 | unwrapped cosine only | 20 | 940 | 1090 | 79.74% |
| 20 | 0 | 1e−6 | 20 | 380 | 510 | 97.72% |
| 20 | 0 | 1e−6 | 80 | 380 | 515 | 97.05% |
| 10 | .4 | 1e−6 | 20 | — | — | 0.0000092% |

The unwrapped cosine uses the exact same formula in real arithmetic and no added side seed. Changing only its floating-point argument reduction eventually destroys the apparent repetition. At amplitude $10^{-6}$ the moving d=20,40,80 sampled energy excursions shrink from 0.046% to 0.00496% to 0.00105%. Threshold agreement survives this refinement, although precise late intensities differ. With the main tag removed at p=20, the same side seed first reaches 0.0001 only at t=1010 for v=.4 or 970 at rest. Roundoff seeding and dynamical growth are distinct phenomena. Even the side-only evolution can eventually be affected by machine seeds and nonlinear mode coupling.

At moving t=480 and d=20, $L=0.007364$ for the $10^{-6}$ seed and $7.372\times10^{-11}$ for the $10^{-10}$ seed. This is close to quadratic intensity scaling with amplitude. Only $8.89\times10^{-8}$ of the former absolute power lies in the injected pair ±3. Checking the injected harmonic alone would miss nearly all of the effect.

## Why the nominally tiny side input matters

A second experiment integrated the derivative of the full recurrence about the exactly repeating p=20 trajectory, with no finite perturbation or differencing of close solutions. For $|u|>10^{-50}$ the variational equation is

$$h_{tt}=\Delta_{X,Y}h+16\Delta_W h+[-0.8+0.1\log(u^2)]h.$$

Below the cutoff, use the constant derivative of the clipped branch. The launch varies the side amplitude while keeping the envelope fixed. On Fix($S^5$), the local derivative is 5-periodic. Its Fourier components have indices divisible by 4, so the linearized evolution preserves every residue class modulo 4 in central Fourier index. A real cosine occupies the two classes of ±k. For k=3 this includes the pair ±1, which would be inaccessible on the ten-site cover. With an exactly neutral background every Fourier index instead evolves independently.

| Initial k on p=20 | Moving gain with main tag at t=600 | Dominant pair | Gain without main tag |
|---|---|---|---|
| 1 | 7.18e15 | ±1 | 7.16e15 |
| 2 | 3.07 | ±2 | 3.07 |
| 3 | 2.79e11 | ±1 | 1.48 |
| 5 | 3.13e11 | ±1 | — |
| 6 | 22.7 | ±6 | — |
| 7 | 1.02e8 | ±1 | — |
| 8 | 362 | ±8 | — |
| 9 | 5.80e8 | ±1 | — |

Gain is total squared tangent norm divided by its initial value at d=20. Pair ±1 carries over 99.996% of final tangent power for every tested odd k in the tagged moving run. For k=3, d=40 gives gain 2.63e11. All tagged runs have forbidden pair fraction below $3.5\times 10^{-27}$. In the neutral k=3 run at rest, roundoff injected into otherwise inaccessible frequencies reaches a fraction of $2.63\times10^{-14}$. The nonlinear t=480 leakage divided by $\eta^2\|h\|^2$ for moving k=3 is 0.99912 for $10^{-6}$ and 1.00022 for $10^{-10}$. At rest the corresponding ratios are 1.00179 and 0.99929.

The carrier alone already amplifies a direct ±1 perturbation. The main tag enables conversion of an otherwise much less amplified ±3 seed into this mode. The group selection rule explains **access** to an unstable sector. It cannot predict the gain or establish asymptotic instability. The data support finite-time amplification on this fixed spatial lattice, with additional axial recirculation possible. No continuum or laboratory claim follows.

## Reproduce

Run `python3 run.py` and `python3 tangent_analysis.py` for all archive checks and summaries. To regenerate with access to the same CUDA host, first run `python3 gpu.py`, `python3 extra.py`, and `python3 tangent.py`. All use a temporary remote directory on cloudml and GPU 3 only. Alternatively compile `wave.cu` or `tangent.cu` with nvcc -O3 -std=c++17 and pass the rows of the corresponding configs() to stdin with one visible device. Double precision and exact subperiod initialization are important. Chaotic late outcomes, especially the unwrapped and smallest seed controls, may be sensitive to compiler and hardware.

Each nonlinear archive row contains p, transverse width, axial length, axial resolution, duration, v, main amplitude, d, side index, seed amplitude, unwrapped flag, time, doubled energy, total power, tag power, main pair, leakage, side pair, transverse tag, transverse leakage, transverse main pair, circular axial center, cylinder tag and axial slab tag. The last two use half-width 5 and the transverse radius is 5. The p=5 side index aliases the second pair and is not an independent channel. Tangent rows contain v, main amplitude, side index, d, time, 11 powers indexed 0 through 10 with conjugate pairs combined, and direct total tangent power. The analysis checks Parseval agreement and completeness.

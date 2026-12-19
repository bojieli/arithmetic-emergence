# Round 441 — what the 42% oscillation is

**The charge oscillation that wrecked five rate measurements has a mechanism, and it is quantitative.**

## The claim

    period  =  pi / |2w - m1 - m2|

The object at frequency ω converts into one quantum of each mass eigenstate; the energy mismatch 2ω − m₁ − m₂ sets an
amplitude beat, and the charge, being quadratic in amplitudes, oscillates at twice that frequency — hence π rather
than 2π.

**m₂ is exact and independently known:** m₂ = √((5−√5)/16) = 0.4156270, a genuine eigenvalue of the 25-cell twisted
Laplacian with the closed form established in round438. **m₁ matches no eigenvalue of that operator** (searched to
3×10⁻³), consistent with its coming from the reduced-sector mass matrix rather than from M₀ directly.

## The test: it was not fitted, and it moved

The formula was suggested by j38's period of 220. It then **predicted a 3.3× different period for j44**, whose ω
differs by only 2.3%:

| object | ω | predicted period | measured | ratio |
|---|---|---|---|---|
| j38 | 0.394592 | 221 | **220** | 0.99 |
| j44 | 0.385336 | 726 | **770** | 1.06 |

**The prediction moved by a factor 3.3 and the measurement followed.** Both runs are complete at t = 20000.

## The sharper test: each object determines m₁ on its own

Inverting the relation per run, using only that run's ω and its own measured period, with m₂ exact:

| run | implied m₁ |
|---|---|
| j38 | 0.359277 |
| j44 | 0.359125 |

**Nothing is fitted jointly.** Taking a fair ±5% on each autocorrelation period (the peaks are broad; the sampling
interval alone would give ±10), the errors are ±0.0007 and ±0.0002, so:

    m1 = 0.3591 +- 0.0002

**This agrees with the reduced-sector value 0.3594 to 0.08%** — a number this report could *not* confirm from the
operator spectrum, now confirmed dynamically by two solitons at different frequencies. **The honest precision is
0.08%, set by j38's period resolution; the naive 0.042% spread between the two solutions overstates it.**

## What is still loose

- **A ~200–220 component appears in BOTH runs.** If 220 arose purely from this beat it should not recur at j44's ω,
  where the beat predicts 726. Either a second mechanism sits near 200, or the harmonic series (220, 660, 880, 1760 —
  all multiples of 220) has its own origin. **The formula explains the long period that appears at j44; it does not
  explain the shared short one.**
- With 5 autocorrelation peaks over 200–1400, a random prediction lands within 6% of *some* peak roughly 30% of the
  time. The single j44 match is weak on its own; **what carries the result is the per-run inversion agreeing, not the
  match.**
- m₁ has no simple √5 closed form (searched num/den over {5±√5, 3−√5, 7−√5, 15−√5, 10−2√5, 1, 2, 3, 5, √5, 2√5} ÷
  {2,4,5,8,10,16,20,32}; nothing within 0.4%).

## The decisive prediction, not yet tested

    period diverges at  2w = m1 + m2,  i.e.  w = 0.38741

**The two objects straddle this resonance** — j44 at ω = 0.3853 sits just below, j38 at ω = 0.3946 just above — which
is why their periods differ by 3.5× despite a 2.3% difference in ω.

**Test — LAUNCHED.** Two new profiles were continued from sol1.2 on Grid(3, 300, 0.05) and solved at chosen ω
(residuals 1.0e-13 and 9.3e-13; the re-solve at the source reproduced the stored J to 0.001 per cent, confirming the
grid reconstruction). Both sit below the J in [52,95] instability window. Each is evolved under `--rule orig` with
**j38's exact configuration** (N = 256, dx = 2.0, pin = 1, NY = 1), so only omega differs:

| omega | J | E | **predicted period** | status |
|---|---|---|---|---|
| **0.388200** | 42.825 | 17.436 | **1998** | running |
| **0.391000** | 41.020 | 16.733 | **438** | running |

**With m1 = 0.3591 pinned from j38 and j44, these are pure predictions - nothing left to adjust.** Together with the
two completed runs they span 220 to 2000, a factor of **9**:

    measured so far:  220 (w=0.3946)   770 (w=0.3853)
    predicted:        438 (w=0.3910)  1999 (w=0.3882)

**Falsification is clean.** If the periods come out near 220 regardless of omega, the beat picture is wrong and the
oscillation has another origin. The w = 0.3910 run needs only t ~ 4400 to show 10 periods; w = 0.3882 needs the full
20000.

## Why it matters beyond itself

1. **It explains the measurement problem.** A 42% swing with a mechanism is a nuisance one can subtract; the five
   withdrawn rate claims were all victims of beating against a known frequency.
2. **It is the first dynamical confirmation of a spectral quantity.** Until now m₁ and m₂ were static outputs of the
   reduced sector. The solitons' oscillation periods reproduce them.
3. **It bears on stable matter.** A resonance at 2ω = m₁ + m₂ is exactly the channel through which an object converts
   into radiation. The suppression table (k_rad/κ = 5.4 at ω = 0.3946, 1.3 at 0.27, 0.8 at 0.2277) and this threshold
   are describing the same physics from two directions.

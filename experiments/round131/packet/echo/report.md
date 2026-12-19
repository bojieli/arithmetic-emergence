# Modular multiplication from two phase ramps and two waits

The [motion study](../report.md) exposed a recurrence caused by periodic boundaries. We used that recurrence as an arithmetic operation. On a 500²×1000 lattice a fixed-duration, forward-only experiment returned all 25 residues for products modulo five, including all 16 nonzero products. A graph with **zero counter twist** also returned 25/25 after calibrating its dispersion. The circuit relies on the periodic Fourier spectrum, a clock, coherent phase controls and a spatial origin. The microscopic commutator of visible graph moves is unnecessary for this experiment.

## Exact arithmetic in a quadratic approximation

Let m be the period in transverse Y sites and ℓ the integer Fourier index. A branch with transverse frequency ω≈ω₀+H k²/2, k=2πℓ/m, gives phase exp[−iπℓ² n/N] after n ticks, apart from a global phase, where N=m²/(2πδH) and δ=.2. For the lower W carrier H=27.63408. The [image test](../images/report.md) explains this calibration.

At a reduced rational fraction n/N=p/d write σ=0 for even pd and ½ for odd pd. Multiplication by exp(2πiσℓ/d) makes the chirp d-periodic. Its cyclic autocorrelation at shift h is proportional to Σ exp(−2πiphℓ/d), which vanishes for h nonzero modulo d. Thus its d Fourier coefficients have equal magnitude 1/√d. Undoing the linear phase expresses the field as d coherent copies at displacements (j+σ)m/d with those complex weights. This is an amplitude identity. Intensities can interfere when copies overlap. Noninteger shifts are interpreted by Fourier interpolation. A two-dimensional quadratic symbol with equal independent curvatures gives d² copies. The observed sign of the d-th Y intensity moment matched (−1)^(pd) for 1/2, 1/3, 2/3, 1/4 and 3/4 across all seven cases, and the lower harmonics decreased in magnitude.

Write Uₐ for the chirp at aN/d ticks. Let V_b multiply both current and previous charged slices by exp(2πiby/m). On Fourier indices this is the shift ℓ↦ℓ+b. With operations applied from right to left,

    Uₐ V_b U₋ₐ V₋b
      ↦ exp[iπa(ℓ−b)²/d] exp[−iπaℓ²/d]
       = exp(iπab²/d) exp(−2πiabℓ/d).

The first factor is spatially uniform. The second translates by (ab mod d)m/d. The equivalent shift in a nonperiodic medium would be a displacement, without a modular identification. On the ring, 2N ticks give the identity for this transverse multiplier. Replacing the reverse wait by 2N−aN/d permits a common total forward duration. This replacement is generally inexact for a real five-band dispersion and does not undo the axial motion.

## What was actually simulated

Use the linear charged tangent equation with γ=0 and the lower W packet at q=.16. The solver evolves the two initial slices by the actual four-tick matrices on the finite graph. It does not impose a quadratic dispersion. The launch is the finite-support projection of a Gaussian of width 9.5 as fixed in the [flat-control addendum](flat.md). Ramps preserve all its shifted coefficients. Waits round to the closest multiple of four ticks. The wait parameter uses only a, and each ramp uses only b. The ramp changes the transverse eigenbasis. [echo.cpp](echo.cpp) includes all five projections on each leg and reconstructs both slices before the next. A signed-time run uses the exact inverse transfer. A forward run applies V₋b, waits n_total−nₐ, applies V_b, then waits nₐ. In the primary case n_total=14,400 at every input. This construction uses two controlled interventions, with an input-dependent switch time. It does not establish autonomous computation in an uncontrolled field.

The receiver uses only d and Z=Σ|ψ|² exp(2πiy/m)/Σ|ψ|². It returns blank for |Z|<.20, otherwise rounds d arg Z/(2π) to the nearest residue. This intensity also equals twice the local variance over counters. The experiment has no neutral mean to act as a receiver. Counter variance or an equivalent charged detector is needed. The file stores labels for scoring. [run.py](run.py) shuffles records and passes only d, Re Z and Im Z to the decoder. This is separation by code interface, without external blinding. All products used for validation are computed after the predictions.

| Transverse period m | Modulus d | Counter twist and calibration | Inverse correct | Forward correct | Single ramp correct |
|---:|---:|---|---:|---:|---:|
| 500 | 5 | Unit, primary | 25/25 | 25/25 | 10/25 |
| 800 | 5 | Unit | 25/25 | 25/25 | 5/25 |
| 500 | 4 | Unit | 16/16 | 16/16 | 4/16 |
| 700 | 7 | Unit | 47/49 | 47/49 | 14/49 |
| 500 | 5 | Flat, same launch and waits | 23/25 | 15/25 | 10/25 |
| 500 | 5 | Flat, adapted launch only | 17/25 | 4/25 | 10/25 |
| 500 | 5 | Flat, adapted launch and waits | 25/25 | 25/25 | 10/25 |

The physical counter period remained five for every display modulus. The primary inverse minimum |Z| was .7336 and the forward minimum .3298. The forecast of reduced forward accuracy failed for these inputs, though its margin above the detector threshold fell. With d=7, the inverse misclassified (6,+3) and (6,−3) by angular errors of ±.5135 residue units. The forward version returned two blanks at (0,±3) with |Z|=.19702 and got all 36 nonzero products right. Blanks are included as failures. Reversing b reversed the primary inverse product on all 25 signed pairs. Omitting both ramps and waiting the entire 2N interval yielded zero on the primary case, scoring 9/25 by coincidence. A single ramp V_b followed by nₐ obtained four of the sixteen nonzero products. The flat lowest band changes the relevant N from 7,199.22 to 6,154.45 ticks. Its success after calibration means timing matters even when the graph twist is absent.

Signed action drift in the calculations was below 4×10⁻¹⁴ relative. The exact phase-exponent identity was checked over 10,415 input pairs for moduli 2–31. The reconstruction of 307 reduced chirps had maximum complex error below 3×10⁻¹². This is a finite deterministic set of cases. Success does not imply exact multiplication for arbitrary periods, arbitrary packets, or interacting fields. The linear calculation permits overall rescaling, since the data and controls are homogeneous. No nonzero physical launch amplitude is certified to remain in the affine interval here.

## Replay

From this directory run `python3 chirp.py`, `python3 compute.py` and `python3 run.py`. Python standard library and C++17 suffice. compute.py combines echo.cpp with the launch-factor definitions from ../spectral.cpp. [Protocol](protocol.md), [controls](flat.md), all decisions and failures (`results.json`). Rows C contain N, omitted launch squared norm and total ticks. Rows I contain sample index, tick, power, signed action and four normalized intensity moments in real and imaginary pairs. Rows E contain a, b, protocol index (0 inverse, 1 forward, 2 single ramp), wait nₐ, power, signed action and first normalized intensity moment. For even d an extra ramp sign is stored to permit the reflected control. The main test uses exactly d signed representatives.

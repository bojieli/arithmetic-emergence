# R1039 · Carrier correction from isolated radial dynamics

**The apparent −.046 coefficient is a response over a particular range of frequencies.** A computed probe on the isolated harmonic solution predicts separate coefficients −.04664, −.03611 and −.04910 for W, M and P. Applied to the asymmetric pulse they attain trajectory RMS 311, 397 and 454 microtime, within one microtime of the respective best constant fits to the signed exposures. A .414 clock with the short taper gives the **opposite sign**. Linearizing around its actual prepared history recovers this sign. No constant can halve trajectory RMS for either .414 preparation.

This is a retrospective calculation on known outcomes. The [initial protocol](protocol.md) specified family and breathing checks. The driven frequency solver, contour and numerical probe choices are subsequent diagnostics. No exposure response was used to fit the physical predictions. The oracle comparisons below use those responses explicitly.

## From static scaling to a driven response

Write the R1029 correction as A − cH, where A is the projected k2 overlap phase inverted on a matched isolated trajectory, p is the k2 norm of the local field divided by its instantaneous scalar, and H = ∫[p − p_iso(A)] dA. The age error E is A − t − ∫b dt for a nominal free center wave b. All scores here use the original dense R1027 readout at t=0…2184. For an independent predicted pair H₁,E₁ of first variations, take c = ⟨H₁,E₁⟩/⟨H₁,H₁⟩ over the full time window. Once calibrated, this single real coefficient requires no knowledge of the incident waveform for deployment.

The continuum equation has cubic force. Multiplying the field and its spatial and temporal arguments by the same constant λ gives an exact static-background rescaling. The carrier frequency multiplies by λ while normalized p is unchanged. An ideal background of 1+b therefore gives zero E and zero H to static order. It does not determine c. Moving along the isolated nonlinear branch instead gives the tempting family slope c = 1/(ω dp/dω). [Implicit differentiation](family.py) of the pinned R486 balance including its outer scalar yields −.18838, −.18096, −.16812, −.19407, −.19507 in W,M,P,.412,.414 order. This direction changes the body. It fails on the broad pulses. A separate crude nonrelativistic fixed-norm dilation has central amplitude varying as inverse radius to power 3/2, kinetic shift as inverse radius squared and central scalar deficit as inverse radius. Treating ω/m−1 as kinetic plus central scalar gives [2(ω/m−1)−(ρ₀−1)]/(1.5p). Here m=.41562694 is the lowest carrier mass. This gives magnitudes .00086–.00804, too small. The approximation neglects the internal nonlinear shifts and assumes a homologous profile.

Instead linearize the four-harmonic R486 equations, using radial midpoint h=.5 to R=500 on r times the field. With perturbation exp(−iΩt), and J multiplying the jth complex carrier by ij in real quadratures, the interior matrix is

    G + F′ + 2iωΩJ − Ω²I .

G includes the static −j²ω² terms. Use the unpinned system for the response. [Outgoing boundaries](edge.py) use the two sidebands jω±Ω separately for each nonzero harmonic in the exterior mass eigenbasis, freezing the asymptotic scalar at its edge value. At zero harmonic use an outgoing wave for the uniform scalar and retain the original static ghost for its massive components. A unit center free wave sin(kr)/(Ωr), k=2 asin(hΩ/2)/h, gives the additive outer source exp(−ikr_last) sin(kh)/(Ωh²) in the uniform channel. Its discrete center normalization differs from one by O(h²Ω²). Real-axis results (`radiative.txt`) include real and imaginary Δp, −iΩδA−1 and their ratio. The original frozen carrier ghost in side.py is only a control. It gives artificial reflections beyond threshold.

At center write the isolated first harmonic as u+iv and the carrier perturbation as U+iV with quadratures extended linearly to complex frequency. To leading harmonic, δA = −(u·V−v·U)/(ω‖u+iv‖²) and δp/p = (u·U+v·V)/‖u+iv‖² − δρ/ρ. The deployed p includes harmonic aliasing and the actual phase calibration. The frequency approximation omits this micromotion. It also neglects drift of the radiating background, the launch taper and the discrete time integrator. At Ω=.001 the real ratios are −.04554, −.04022, −.04714, −.04633 and −.06639. At Ω=.010 they are −.02809, −.03799, −.05498, +.00101 and +.01241. Nonzero imaginary parts mean that a real coefficient cannot in general cancel both quadratures. The .414 excitation threshold m−ω≈.001627 is much lower than W's .008627 and M/P's .021035.

[Contour inversion](contour.py) samples Ω=2πk/6400 + .0013i for k=0…72. Multiply the damped signal transform by each response, recover real histories by inverse transform, undo damping, then integrate in time. The vertical shift suppresses wraparound and avoids sampling narrow real resonances. Compute the coefficient once with a synthetic unit sin⁶ pulse on 420…932, independently of which exposure is scored. Widths 256 and 1024 give sensitivity checks (`fixed.txt`). The choices are illustrative, with no claim of a special low-frequency limit.

## Measured outcomes

Trajectory RMS / mean absolute bias at 2096…2176, pooled over both signs, in microtime. The oracle minimizes trajectory error over all real c on the signed pair. It does not minimize late bias. R1036 uses a delayed asymmetric drive at fixed .414.

| Profile and drive | Raw | Fixed −.046 | Isolated 512 probe | Oracle c | Oracle RMS |
|---|---:|---:|---:|---:|---:|
| W R1028 |1005 / 1476|310 / 52|311 / 37|−.04546|310|
| M R1028 |2073 / 386|677 / 242|397 / 273|−.03624|397|
| P R1028 |3167 / 3039|502 / 426|454 / 250|−.04935|454|
| W R1027 |1307 / 1988|312 / 46|312 / 37|−.04646|312|
| M R1027 |2281 / 806|677 / 237|317 / 270|−.03636|317|
| P R1027 |3517 / 1812|412 / 249|339 / 237|−.04930|338|
| .412 R1034 |385 / 609|270 / 98|264 / 118|−.03321|245|
| .414 R1034 |484 / 41|693 / 43|675 / 42|+.04686|388|
| .414 R1036 radius 96 |343 / 48|532 / 43|516 / 42|+.04145|264|
| .414 R1036 radius 200 |260 / 285|144 / 146|144 / 157|−.04365|144|

A diagnostic using the actual input b in the frequency solver predicts R1028 c of −.04575, −.03605, −.04915. The respective relative RMS errors against the raw odd age error (half signed difference) are 1.93%, 4.08%, 5.13%. On .412 and .414 short they are 24.1% and 115.8%. For delayed .414 the errors are 122.0% and 13.35% at 96 and 200. The harmonic orbit represents the extended preparation far better.

The zero-area cases fail. For W, P, .412 and .414, 512-probe scores (`fixed.txt`) are respectively 380 / 463, 604 / 510, 259 / 363 and 255 / 223 against raw 407 / 553, 574 / 532, 315 / 499 and 268 / 281. Even the best fitted trajectory RMS values are 380, 553, 209 and 244. The signed mean component alone is large in these tests. Linear calculations also need higher frequency support on these waves.

## Why the .414 sign flips

[Forward variation](tangent.py) uses the R999 radial solver along the actual unforced preparation at h=1, dt=.0625, including the full center phase lookup. The matched-input odd trajectory agrees to .53% for .414 R1034, .41% for delayed short and .03% for delayed extended. Corresponding c are +.04679, +.04137 and −.04382. On .412 it predicts −.03326 with .14% trajectory error. It uses the specified input and includes the response of the nonstationary isolated body. This is a mechanism check. Tangent differencing uses ±.002 times the physical amplitude through the readout. Large steps through the truncated quadratic field give large spurious cubic phase shifts. The even finite differences are unreliable from interpolation stencil changes as in R1031. They are logged but excluded from all predictions.

The isolated phase slope standard deviation changes from .004934 to .0000478 as the cutoff increases. The p standard deviation changes from .002991 to .0000487. For [decomposition](bias.py), compare the odd projected phase difference divided by .414 minus ∫b to the full odd calibrated E. Treat their difference as the lookup contribution. Project each on odd H. At 96 the contributions to c are −.01560 from the fixed-frequency comparison and +.05697 from the lookup. At 200 they are −.04605 and +.00223. The total odd change between preparations has RMS 426.43 microtime. Its projection shares are 28.1% and 71.9% respectively, using the inner product with the total change divided by its squared norm. These are decomposition-dependent shares, not independent variance fractions. Both actual phase dynamics and calibration matter. The sign reversal already appears in the linear response with the shorter taper.

An independent sin⁶ probe (`probecheck.txt`) over 420…932 through this time-dependent linearization supplies c=+.041345 at 96 and −.046180 at 200. The corresponding delayed trajectory RMS values are 263.79 and 144.45, close to the unrestricted optima. Reusing the short coefficient on undelayed .414 yields 389.98 RMS but worsens its zero-area control to 285.29. On .412 the same probe computes −.03513, giving 245.21 asymmetric RMS. This requires the initial preparation and simulated equations during calibration, without using the test pulse for the coefficient.

## Numerical scope and replay

A second contour (`check.txt`) with period 4800, damping .0018 and 126 positive bins extends angular frequency coverage from .0707 to .165. The asymmetric c changes by at most .000012 across W and both .414 schedules. The synthetic 512 coefficients change by at most .000004. Zero-area predictions change substantially, including a sign change for W, so the frequency calculation on those signals is unresolved. The signed measured error floor for a constant c follows directly from the records, independently of this numerical limitation. The contour comparison does not assess radial mesh or harmonic truncation errors.

Run `sh replay.sh` to score the compact responses using local archives. `sh replay.sh full` regenerates them from R486, R494, R1034 and R1036 with the R999 forward binary and R417 Python environment. The score log (`scores.txt`) includes both aggregate and mechanism diagnostics. Only dense stationary radial records are tested. Irregular sampling and held-out motion require separate checks.

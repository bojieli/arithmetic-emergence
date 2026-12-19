# Two product detectors without a supplied spatial origin

**One stationary receiver can use an internal phase measurement. A pressure-only array can instead compare two spatial harmonics.** Both recovered all tested products without a coordinate label. Both require an oriented reference. A deliberate phase error in either reference changed every product. The second detector also worked on a short arc of the ring, at a substantial cost in precision.

## Why the original pressure record is insufficient

Keep the [R131 limiting scalar theory](../../round131/hidden/report.md) on a 2π ring with slow coordinate X and internal residues x,y,z,W modulo five. At rest, write .1 cos(δz) at x=a,y=0 and .1 cos[δ(z+W)] on y=b, where δ=2π/5. A short y step changes the counter by qx. The neutral winding reference is .05 cos(δW+X). All three preparations evolve freely under the same rule with coupling γ=.001.

For fixed b, moving from column zero to a amounts to an internal permutation and a translation of X by qabδ. The permutation changes x by a, z by qay and W by −qab. It preserves the internal energy. The slow displacement restores the winding reference. Consequently all cell-averaged stresses for different a are spatial translates of the same history. Any translation-invariant function of that history must return the same answer. Combining arbitrarily many stress harmonics cannot remove this obstruction without additional physical information.

## Receiver 1 uses a local internal harmonic

At the same unknown X record energy E and energy flux F at t=.75, .8, .85. In the continuum E_t=−F_X and F_t=−c² P_X, where P is longitudinal pressure. As in [R132](../../round132/local/report.md), define

    J = [−(E₊−2E₀+E₋)/h² − i(F₊−F₋)/(2h)] / c²,   h=.05.

For pressure consisting of a constant plus A cos(X−φ), J approximates A exp[i(φ−X)]. R132 used a supplied exp(iX). Here the receiver also measures a local internal component of the field U at t=.8,

    R = 2 mean over internal coordinates of U exp(−iδW).

In free evolution R is a real oscillating amplitude times exp(iX). The receiver uses JR, doubles its angle, divides by δ, rounds and multiplies by three modulo five. It requires |J| above 10⁻¹⁰ and |R| above .001. No coordinate enters the calculation. The approximation can fail near a zero of the reference, under nonlinear mixing or when higher spatial harmonics dominate the derivatives.

At 20 grid points, all 25 ordinary products, 25 reversed-twist results and 25 zero-twist checks passed at every site. Removing internal calibration left only 375 correct among 1,500 correlated active views. The 33 missing-input and 25 zero-interaction trajectories gave no false activations. On 40 points all 25 ordinary products passed at every site and 11 omissions were silent. The largest observed doubled-angle residual was below .078 radians on these two grids, compared with the π/5 decision margin.

Removing the winding reference left all 25 primary active cases silent. Physically shifting the winding reference alone by δ preserved all 25 answers because the internal measurement shifted with it. Rotating only the internal readout phase by δ moved every answer by +1. Knowledge of the internal W orientation and phase convention replaces knowledge of X. The local stress record still involves spatial derivatives and internal averages.

## Receiver 2 uses pressure alone and a second physical reference

Add one standing second-counter mode to the same initial field, with no initial velocity,

    U_ref = A χ(y) cos[2δ(z−qxy)] cos X,   A=.002,
    χ(0)=1,     χ(y≠0)=(√5−1)/4.

For q=0 use A cos[δ(2z+y)] cos X. The new wave is orthogonal in counter frequency to the writes. Its squared amplitude supplies a second spatial pressure harmonic. The extra preparation breaks the previous translation degeneracy because the factor cos X stays fixed as a changes. The interaction between this standing wave and the rest of the field is indirect through the neutral component.

At t=.8, use evenly spaced pressure samples from one simultaneous exposure. Form Y₁,Y₂ as twice the spatial means with weights exp(ijX) for j=1,2, using the array's own origin. Require |Y₁|>10⁻¹⁰ and |Y₂|>10⁻⁹. Return

    4⁻¹ round[2 arg(Y₁² conjugate(Y₂))/δ]   modulo five.

Changing the origin by s contributes factors exp(−is) and exp(−2is) that cancel exactly for Fourier coefficients and for cyclic relabeling of a full array. Decimation can introduce aliases. The product prediction also assumes that the standing wave does not appreciably disturb the phase of the first harmonic.

An independent free-wave calculation predicts the second coefficient. For grid spacing h_X define G=c²[2 sin(h_X/2)/h_X]² and m²=Dκ₀(5−√5)/2 using the R131 constants. With Ω²=G+m² the prediction is

    Y₂ = A² mean(χ²)/8 [Ω² sin²(Ωt) − (m²+G cos h_X) cos²(Ωt)].

The maximum relative difference in the nominal standing-wave panel was 2.10 × 10⁻⁹, comparable to the free numerical control. The smallest primary |Y₂| on the 20-point ring was 7.90 × 10⁻⁸ to three significant figures.

Both the full ring and a ten-sensor array recovered all 75 targets on the primary grid and all 25 ordinary products on the 40-point grid, at every tested cyclic origin. The same 58 primary and 11 refinement controls remained silent. In the earlier single-reference field, all active cases failed the second-harmonic gate. Removing just the winding reference from this two-reference preparation also left all 25 cases blank.

A shift of +δ to only the standing wave moved the 25 ordinary outputs by +1. Applying it only to the winding wave moved them by −1. The procedure removes a common spatial translation. Independent phase errors do not cancel. On the 20-point amplitude sweep, A=.00002 and .0002 left all 25 products blank because the second harmonic was too small. A=.02 passed 25/25.

The two receiver designs are separate preparations. Applying the first receiver unchanged to a field with the nominal second wave introduced large unwanted second-harmonic derivatives and false activations. The local derivative estimator assumes a dominant first harmonic.

## How much of the ring must be observed?

The [compact-array follow-up](compact.md) used five adjacent pressure samples to solve for a constant and the first two sine and cosine pairs. On a fresh 60-point grid it misclassified 280 of 1,500 active views. A winding reference alone permits a fifth spatial harmonic by symmetry. Including both fifth-harmonic components in a seven-sample fit restored all 1,500 decisions and kept 2,160 control views silent. The seven samples span 10% of the ring. These counts come from 25 active and 36 control trajectories viewed at each position.

For each target frequency k the weights wⱼ satisfy Σ wⱼ exp(−ilXⱼ)=2 if l=k and zero for all other included frequencies. The fitting program constructs the corresponding interpolation polynomials and checks this identity. If every pressure sample has absolute error at most η, the coefficient error is bounded by η Σ |wⱼ|. For the seven-sample fit on 60 points these factors were about 641,000 and 186,000, compared with two for each full-ring harmonic. Taking both gates and the observed angular margin into account, sufficient error limits across all views were 5.09 × 10⁻¹⁷ per pressure sample for the short arc and 1.70 × 10⁻¹¹ for the complete grid. These bounds concern errors in reported pressure after simulation. They do not include evolution error, timing uncertainty or reference drift.

## Scope and replication

The tests use the same canonical energy, flux and longitudinal pressure as R131. Mean energy drift through the primary observation window stayed below 1.29 × 10⁻¹⁴. The time step was .0125. These are prepared solutions of a limiting multiplet equation. The internal phases, grid orientation, observation time and relative spacings are supplied. Neither method shows that an observer could infer all these resources without calibration.

Run `sh replay.sh` to score the archives or `sh replay.sh --fresh` to repeat the C++17 trajectories. The [main protocol](protocol.md) and follow-up have separate hashes. The binary files store K,G,V,F and the real and imaginary parts of R at each spatial point, in little-endian binary64, at t=0,.75,.8,.85. The main acquisition order is in acquire.py and the fresh grid in extra.py. Both trajectory archives matched their hashes in a clean rebuild.

# R594 — An isospectral change shifts both the clock and its instability

At fixed harmonic action the altered Hamiltonian admits nearby approximate periodic cores. **The strong mixed carrier slows by .0833% and the ratio of its breathing period to its carrier period falls by about 1.9%.** In the pure case the changes have the opposite sign and much smaller magnitude. The short observation window misses an important effect. The strong mixed solution loses the native inversion-odd instability in this calculation, but acquires a growing radial breathing mode with an e-fold time near 10,000.

These findings concern particular bound states in a selected family of nonlinear field theories. The tests fix the continuum kinetic term and the complete linear internal spectrum. They show that these choices alone do not determine nonlinear matter or its clock ratios.

## Fixed-action construction and prediction

Write the field as a sum of harmonics Aⱼ(x,y,r) exp[ij(4πz/5−ωt)] through |j|=4. As in R486 the coefficients satisfy inversion symmetry and A₋ⱼ=Aⱼ*. In every convolution term of the force replace M(j) for **all** j=0 mod 5 by the horizontal double-step graph Laplacian divided by eight. This includes j=±5 in the product even when the individual fields stop at 4. The replacement is orthogonal conjugation on the neutral counter subspace only. It preserves the linearized eigenvalues but does not commute with pointwise multiplication by the field. The altered real-space force and harmonic convolution agree to 1.1×10⁻¹⁶ on a sample of 32 phases.

Use the R571 linear solve for the radial coefficients and frequency at fixed Q=ω∑j²∫|Aⱼ|², with the sum over both signs. This is a cycle action of the truncated solution. It is only approximately conserved in radiative time evolutions. The omitted phase-pin component leaves a peak retained residual of at most 6×10⁻⁹. Additional harmonics, outgoing boundary approximation and subsequent tapering contribute separate defects. R=500 and h=.5, with N=3, R=250 as a check. Static predictions were frozen before the quench measurements. R595 used the exported states directly. Values below are rest frequency shifts in ppm relative to each unaltered state.

| Initial family | New ω | N4 shift | N3 shift | R595 200…950 | R595 400…950 |
|---|---:|---:|---:|---:|---:|
| Mixed .394591845 | .3942632250 | −832.810 | −832.839 | −831.635 | −831.748 |
| Pure .394591845 | .3946627799 | +179.768 | +179.992 | +178.719 | +178.728 |
| Mixed .407 | .4069665017 | −82.305 | −82.706 | −81.897 | −81.885 |

The weighted first-harmonic changes are 1.87%, .413% and .702%. The exported mixed.npz, pure.npz and weak.npz have R494 coefficient A, radial derivative B and w. A and B are tabulated at r=.02i, i=0…20000 with the vacuum removed, first axis r and last axis the 13 independent inversion representatives. Higher harmonics from j=2 taper from 200 to 280. The approximate harmonic profiles prior to taper are in alt_*_1000_4.npz.

### Quench and independent radial prediction

The initial field in R592 was either unchanged or mapped by the orthogonal conjugation on the mean over z. Neither is an equilibrium in the altered theory. I applied both launches and both Hamiltonians to the full 125-field radial problem. Use fourth-order spatial differences on r(X−1), synchronized leapfrog, an outgoing boundary for the mean and damping of the remaining waves. Measure the fitted phase of the central counter-2 vector. Independent predictions were locked at h=1, dt=.05, R=750 before reading altered R592 trajectories. In the table each entry gives the radial prediction followed by the R592 measurement at start 200, end 950, in ppm.

| Family | Unchanged launch | Mapped launch | New equilibrium in radial evolution |
|---|---:|---:|---:|
| Mixed | −746.876 / −746.920 | −772.241 / −772.263 | −831.509 |
| Pure | +101.228 / +101.268 | +176.234 / +176.278 | +178.654 |
| Weak | −193.037 / −193.044 | −201.740 / −201.746 | −81.891 |

The largest absolute difference between the radial prediction and R592 across both starts is .044 ppm. These are cross-code tests of the same PDE and launch. A second radial calculation with h=.5 and dt=.025 gives equilibrium shifts −831.392, +178.919 and −81.927 ppm. In the longer 3000…6400 window at h=1, dt=.05, R=400 they are −831.405, +178.605 and −77.401. The weak case is sensitive to the second harmonic and box. Over this same window the two weak quenches still give −173.105 and −181.939. A short quench rate can therefore misrepresent a fixed-action comparison even in sign-correct examples. See static.txt, resid.txt, frozen.txt, compare.txt and scores.txt.

## Weak-binding mechanism

In the R482 reduction the charged fundamental is u times Uc, with mean squared length of Uc equal to 1/2. The mean-zero part of its squared intensity b=|Uc|² drives the neutral correction. For the horizontal Laplacian D and carrier eigenvalue μ=m², eliminating that correction gives the quartic term bᵀKb/25 with

    K = [D − (D+2μI) D⁺ (D+2μI)]/2.

On mean-zero modes K=−2μI−2μ²D⁻¹. The second-harmonic contribution is unchanged. Doubling the steps permutes the eigenvalues against the Fourier coefficients of b. For pure orientation only one horizontal axis contributes. Its four nonzero Fourier magnitudes are equal (8.18136 with the unnormalized transform), so the quartic change cancels. For the mixed orientation the magnitudes along that axis are 1.19027 and 4.50710 for the first and second pairs. The new eigenvalues favor the stronger pair. The minimized total quartic coefficient λ drops from .09933902 to .07394459. Both pure values equal .44503736 to roundoff. The new mixed stationary direction has overlap .99999661 with the original. The two lowest normalized angular curvatures change from .02702, .06768 to .03552, .05027. This is a local orientation calculation.

The small-binding Schrödinger–Poisson scaling at fixed m gives u∝Q² and radii proportional to 1/Q. The energy difference Δλ∫u⁴ scales as Q⁵. Differentiating at fixed action gives a parameter-free leading frequency shift

    Δω/ω ≈ 5 Δλ ∫u⁴ / (m² ∫u²).

This expression was checked after seeing the first two mixed shifts and before extending to the last two. Results use tighter residual and action tolerances for both arms. All values are ppm.

| ω | Leading mixed | Solved mixed | Solved pure |
|---|---:|---:|---:|
| .412 | −35.508 | −33.790 | −.04755 |
| .414 | −7.1954 | −7.0358 | −.00890 |
| .415 | −1.0723 | −1.0630 | −.00032 |
| .4153 | −.2920 | −.2899 | −.00003 |

The leading prediction tracks the mixed result to about 1% near the weakest points. Pure is much smaller, with its smallest shifts sensitive to numerical precision and finite domain. The looser calculation in scaling.log even changed a sign. Only the cancellation at leading order and relative suppression are reliable here. See weakchange.txt and precision.log.

## Orientation and radial stability are distinct

Using the R482 Schur complement for perturbations of the carrier orientation gives a lowest normalized inversion-odd value −.000952 on the original mixed core and +.002099 at matched action on the altered core. The original root γ=+2.4684×10⁻⁵ is real, while the altered root has |Im γ|=3.2559×10⁻⁵ from the real part of the projected determinant with frozen outgoing impedance. N=3 and N=5 give 3.2507 and 3.2543 in those units, h=.25 gives 3.2639. The sign change on the altered branch lies between .3925 and .3930. The .407 mixed odd minimum stays positive and the pure minimum becomes more negative, −.379 to −.567. These are channel-specific statements. The R482 positive-growth root search interval was too short for the pure case, so its rate is not inferred from that search.

A direct 125-field odd tangent, paired with finite initial perturbation of peak size 10⁻⁵, drops to .142 of its starting norm at t≈44820 for h=1 and 1.25, dt=.1. A fit to a sinusoid in squared norm up to 60000 gives an angular frequency of the underlying perturbation 3.476×10⁻⁵ and R²=.99996. The finite odd part and tangent agree to 3×10⁻⁷ of initial norm there. At dt=.15 the minimum comes sooner at 42474 and the rate is 3.718×10⁻⁵. This supports an oscillatory mode with a significant time-step error. By t≈96000 the dt=.1 norm has overshot unity to 1.23 and its background has evolved. This loss of periodicity led to a separate study of radial growth. See orient.txt, cross.txt and tanscore.txt. The unperturbed tan4 control contains no finite odd perturbation so its nonlinear comparison column is inapplicable.

## Independent prediction for R598

I perturbed the width of all charged harmonics by ±.005, multiplying their amplitudes by the inverse 3/2 power of the scale. Fit a line plus one sinusoid to the difference of the central log amplitudes and multiply the fitted period by the mean carrier phase slope. The percent change is independent of the 2π convention. Primary h=1 dt=.05 R=1221, control h=.5 dt=.025 R=450. The first large-domain attempt read beyond the interpolation buffer. The error caused a sudden central jump and was corrected by extending the exterior storage. The rejected values are in rejected.txt. All primary numbers below were recomputed and locked before consulting R598 outputs.

| Family | Window | Native period | New period | Predicted change | Control |
|---|---|---:|---:|---:|---:|
| Mixed | 200…2050 | 708.454 | 695.540 | −1.90443% | −1.90559% |
| Mixed | 400…2050 | 707.753 | 695.322 | −1.83811% | −1.83919% |
| Pure | 200…2050 | 724.265 | 725.675 | +.21261% | +.23152% |
| Pure | 400…2050 | 723.369 | 724.916 | +.23180% | +.25213% |

R598 axial rest trajectories gave −1.90455% and −1.83820% mixed, +.21370% and +.23303% pure. The largest discrepancy is .00123 percentage points, within the registered .15 tolerance. See predicted.txt and axial.txt. R² ranges from .9904 to .9959. The pure period changes with the fit window. The ratio is dominated by the strong mixed difference.

## Instability of the radial breathing mode

For linear sidebands growing as exp(zt) in the rotating harmonic basis, use the pencil

    J(z) = H − 2zB + z²I + G(z) − G(0).

H is the real static Hessian without a phase pin. B acts as multiplication by ijω on positive harmonic coefficients. The boundary correction G updates each outgoing ghost in the complex ±j basis, using wave number squared (jω+iz)²−λȲ² at the outer edge. Use the outgoing branch for propagating waves and the decaying branch for closed channels. The zero harmonic includes the outgoing massless monopole. Probe the inverse pencil along the normalized dilation u of the fundamental and find zeros of 1/(uᵀWJ⁻¹u), where W includes the multiplicities of the inversion representatives. This tests modes with overlap with dilation. A failed Newton search can miss a pole.

Starting near the R513 periods finds native mixed T=706.720 and pure T=732.696, with respective damping rates 8.84 and 7.62 times 10⁻⁷. The altered pure period is 734.592 with damping 7.48×10⁻⁷. On the altered mixed branch a slow-converging root at T≈694 had unusually large damping. A search on both sides of the imaginary axis revealed **a second, growing pole**. At N4, h=.5, R=250 its exponent is .0001005492+i.0090496124. R=150 and 250 already agree to under 2×10⁻¹¹ in that exponent. At N3 and N5 the growth is .0001016173 and .0001005079. At N4 h=.25 it is .0001008082 and T=694.56. See resonance.txt, near.txt, positive.txt and collision.txt.

In the ±j basis evaluate the signed fraction of the sideband action by summing (jω−Im z) times the integrated squared sideband amplitude and dividing by the sum of the absolute contributions. On the growing pole that fraction is .000096 at R150. The largest terms are −.493 from −1, +.334 from +2 and +.166 from +1. At ω=.393813225 the two nearby poles have signed fractions −.278 and +.384, with imaginary parts .009170 and .009050. At ω=.394663225 the signs remain opposite. Their mixing near the center is consistent with a collision of opposite-action modes. The approximation uses a finite radiating background and outgoing boundaries. A rigorous Krein-signature proof would require a closed stationary system.

The large growth is concentrated in a narrow interval. In an N4 scan, growth near .393888 is 3.25×10⁻⁵, increasing to about 10⁻⁴ around .394263, and down to 1.72×10⁻⁵ at .394563. At .393863 and .394588 the breathing-like poles have weak damping. The partner poles there have small *positive* real parts of 1.84 and .83 times 10⁻⁶. Consequently the scan brackets the strong resonant band only. There is no claim of strict stability outside it. Native N3 shows a similar band at lower frequencies, with growth from 4.72 to 10.06 times 10⁻⁵ across sample points .393292…393892. At the matched action the native state lies outside this strong band and the altered one inside. See edges.txt, second.txt, nearby.txt and band.txt.

### Direct nonlinear verification

Use smaller ±.0002 width perturbations, T=50000, R=450 and h=1. In each 3000-unit interval fit the log-amplitude difference to a sinusoid plus trend. Use the slope of the log fitted oscillation amplitudes from t=18000…48000. The discrete predictor first solves a stationary background at fixed action with fourth-order spatial correction and discrete leapfrog time dispersion. In the sideband pencil replace z² by [2sinh(z dt/2)/dt]² cos(jω dt), and z jω by sinh(z dt) sin(jω dt)/dt². The second-order outgoing boundary approximation is retained. For dt=.1 this predictor was developed after the observed growth fell below the continuum prediction. The dt=.05, .025 and .15 behavior was predicted before analyzing the respective traces.

| dt | Predicted γ ×10⁵ | Measured γ ×10⁵ | Predicted T | Measured T in 45000…48000 |
|---|---:|---:|---:|---:|
| .025 | 10.087 | 9.972 | 695.08 | 695.29 |
| .05 | 10.046 | 9.930 | 696.10 | 696.44 |
| .10 | 7.693 | 7.642 | 700.21 | 700.51 |
| .15 | −.100 | +.423 | 697.56 | 697.91 |

The large step detunes the resonance. Its small residual growth is not accurately predicted. The native control at dt=.1 yields .026×10⁻⁵ by the same paired estimator. The altered measurements at dt=.025 give nearly the same result from the pair mean, 10.001×10⁻⁵. Early growth in this mode is already present because the launch differs from the smooth continuum solution. An apparent timing agreement through 2100 therefore does not establish long-lived stability.

A comparison at the **same ω**, with distinct actions, reverses the result at .393591845. At dt=.05 native growth is 9.255×10⁻⁵ with T=678.87. The discrete calculation gives 9.357×10⁻⁵ with T=678.54. The altered comparison gives only .052×10⁻⁵. At .3955 neither test shows comparable growth, with native and altered measured slopes −.086 and −.093 times 10⁻⁵. These tests isolate an interaction-dependent shift of a finite instability band. They do not exclude other growth channels. See discrete.txt, longfit.txt, matchedpole.txt and matchedfit.txt.

## Reproduction

Run `sh replay.sh` with Python, NumPy and SciPy available. It verifies the primary prediction hashes and reanalyzes local data. The initial static protocol was preserved as static_protocol.md when the supplementary quench prediction was appended. Set STATIC=1 for the numerical harmonic calculations. RERUN=1 uses CPU work on cloudml3 and needs the R501 input binaries there. The R598 comparison uses its two signed rest trajectories and R536 files. The exploratory changes of analysis are recorded in additional.md, tangent.md, width.md and resonance.md.

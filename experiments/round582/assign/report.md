# R582 — Why two preparation corrections can be nearly equal

**In weak binding the charged envelope responds equally to either speed to leading order.** The weak limit gives a mechanism for near equality of the signed preparation errors. It does not require identical errors for the finite moving states. The neutral field, higher harmonics and finite timing windows distinguish the two speed changes.

## Registered comparisons

The R571 result predicts the equilibrium weight α=.06283480315 for the mixed core at ω=.394591845. Write a for charged speed, b for neutral speed, v for the fitted trajectory speed and Ω for the carrier phase slope on that trajectory. Report

    y = log[(Ω_move/Ω_rest)/sqrt(1−v²/a²)]
    k = (b/a−1)v²/(a²−v²)
    y − y_unit ≈ log(1+α k) + (a+b−2) D/2.

The stationary term is R571. For a common speed change the charged-envelope contribution D follows from independent unit-speed measurements. The coordinate change x′=x/c sends the unchanged launch to q(cx′). Its derivative is minus the norm-preserving width derivative from R536 minus 1.5 times the amplitude derivative from R526. R571 combined these. For the peak D=−.00727511 at start 200 and −.00762221 at start 400. Thus each ±1% pair in R578 and R581 has a predicted log half-difference correction of −36.376 or −38.111 ppm. R580 changes both speeds by ±2% so has four times these values. The protocol, code and text predictions were hashed before reading the ±1% kick measurements. The primary predictions use the measured v in the formulas. The illustrative columns in frozen.txt include the additional log of the charged-to-unit dilation ratio at v=.435.

## Weak binding derivation

Use a positive-frequency packet near its rest mass m. At leading order the slow complex envelope obeys a three-dimensional Schrödinger equation coupled to the Coulomb field produced by the neutral monopole. Eliminating that field gives kinetic and potential energies per particle scaling as

    E(L)/Q = a² A/L² − B Q/(b² L),    A,B > 0.

The omitted constant rest energy is m. This is valid for low gradients, negligible leakage into higher harmonics and quasistatic neutral response. The equilibrium length at fixed action Q is proportional to a²b²/Q, with logarithmic derivative two under either speed. The same result applies to the whole equilibrium envelope by spatial rescaling of the Schrödinger–Poisson equations. Its normalization fixes the central charged amplitude proportional to L^(−3/2). The neutral depression at the center scales as Q/(b²L), giving neutral share 2/3 rather than 1/2. The stationary energy per particle is −T and the chemical-potential correction −3T, with T proportional to Q²/(a² b⁴). Differentiating gives approximate rest slopes of **12T/m neutral and 6T/m charged**, and α≈4T/m.

### How a phase kick couples to size

Set β=v/a. The kick imposes a spatial phase gradient with the rest momentum field still proportional to the rest angular frequency. In the weak-binding limit the dominant positive-frequency part of a KG packet at that momentum has a field amplitude factor (1+γ⁻¹)/2. The negative-frequency part is O(β²) in amplitude and O(β⁴) in norm. In the charged comoving frame the uncontracted launch is stretched by γ along motion, so the positive component retains unit norm through order β². Envelope velocities from the residual width of its momentum distribution and the tilted initial slice are higher order in weak binding. This argument assumes the separated negative-frequency packet and initial neutral transient do not change leading trapped actions.

Decompose the uniaxial stretch into a spherical log dilation β²/6 and a traceless quadrupole of order β². An initially spherical equilibrium subjected to small speed changes has a radial mismatch −2(δa+δb). To leading order in β²δc the quadrupole has no overlap with this radial mismatch. The moving and rest launches therefore differ in the square of the radial displacement by

    [β²/6 − 2(δa+δb)]² − [−2(δa+δb)]²
       = −(2/3) β²(δa+δb) + O(β⁴, β²δc²).

A stationary center frequency whose leading excitation correction after averaging is Cλ² for a log dilation λ acquires the same residual term −2Cβ²/(3m) under either speed. This equality is conditional. A persistent linear term at finite windows, coupling between the quadrupole and the moving anisotropic force, unequal leakage or a different launch can alter the result. In particular there is no exact exchange symmetry between the neutral and charged fields. Projecting the acceleration variation onto the neutral field annihilates its contribution to the initial charged acceleration. Projecting onto charged fields gives 2ΔX_ch, generally nonzero. Equal response at all times is excluded.

## Computing the dilation coefficient independently

An initial virial estimate would equate the center phase drift to the mass-weighted rate and give C=3T. That estimate fails. A bound internal mode with action I and frequency Ω contributes Ω(Q)I to the energy. Its frequency scales as Q² under Schrödinger–Poisson scaling. The derivative at fixed I shifts the carrier by 2Ω I/Q. At Q=1 a trapped excitation of energy E therefore contributes 2E. A continuum mode at Ω>|μ|=3T escapes with action approximately E/Ω. The remaining ground-state chemical potential rises by 6T E/Ω. With a small log dilation costing Tλ², the resulting estimate is

    C/T ≈ 2 − 2∫_{Ω>3T}(1−3T/Ω) dE / E_total.

This uses a linear spectral partition and assumes outgoing continuum modes leave the core. The lowest discrete mode need not account for all the energy.

The independent radial experiment uses −Δ for the kinetic operator and −2∫ρ(y)/|x−y| dy for the potential. Normalize u=√(4π)rψ to ∫u²dr=1. Find the stationary solution by normalized descent. For the linear test diagonalize L=−∂²+V−μ on the subspace orthogonal to u and form L^(1/2) P L^(1/2), where P is the real Hessian L minus the integral operator with kernel 4u(r)u(s)/max(r,s). Its eigenvalues are Ω². Project L^(−1/2)(−u/2−ru′) onto those eigenvectors and weight the squared coefficients by Ω² for the excitation energy distribution.

At h=.125, R=256 the lowest oscillation carries 90.07% of the energy. About 3.54% is above threshold. The predicted C/T is 1.98295, changing by under .00004 across the tested domains and spacings. This spectral correction was tested after seeing that nonlinear measurements favored 2 over 3. For the nonlinear test propagate ±.01 and ±.02 logarithmic dilations and the undisturbed reference by split-step sine transforms with an outer damping layer. Use the centered second difference of the origin phase slope per injected energy. With h=.125, dt=.025 and t=500…3500 it gives 1.98365 and 1.98335. At twice both steps the results are 1.98572 and 1.98543. Doubling the domain at this coarser spacing changes the values by less than .0001. The escaping mass is more sensitive to the absorber than the phase measurement. See project.txt, spfit.txt and sp.log.

Hence the expected preparation correction per speed relative to the static neutral sensitivity is approximately −1.983/6 = −.3305 in the joint weak-binding and small-kick limit, for well-averaged rates. This is a limiting estimate. The numerical R571 preparation corrections use measured independent slopes from the finite model.

### Finite-speed limitations

A weak-binding variational estimate includes the axially stretched positive packet. Its action multiplier is ρ=(γ+1)²/(4γ). In the charged comoving frame the neutral Coulomb kernel has longitudinal stiffness b²+(b²−a²)γ²β² and perpendicular b². Angular averaging on a stretched spherical density gives atanh(v/b)/(v/b). With A=(1+1/γ)/2 the kinetic and potential energies per particle in units of T are a²(1−β²/3) and −2A² atanh(v/b)/[(v/b)b²]. At rest these reduce to a² and −2/b². The first-order change of equilibrium binding under the split follows by averaging the angular stiffness perturbation. In affine.py I used the equilibrium chemical potential and assigned a 1.98295 coefficient to the excess energy. At v=.435 this gives signed preparation fractions −.291 neutral and −.224 charged relative to the weak static neutral response. They are no longer exactly equal. Taking a coefficient of 3 instead gives −.479 and −.324, farther from the R557/567 normalized residuals near −.245.

The quadrupole calculation in quad.py also shows the radial coefficient is approximate. The traceless share of a small uniaxial log stretch contributes 28T/45 per squared stretch. This follows by expanding kinetic T(2+exp(−2λ))/3 and Coulomb −2T ∫₀¹[1+(exp(2λ)−1)s²]^(−1/2)ds to second order and subtracting the T/9 radial term. The projection gives .62221T at h=.0625. Its lowest mode holds about 62% and the continuum about 16%, for C/Eexc≈1.929. The quadrupole contributes only at higher order than β²δc in the equal-assignment argument.

A separate finite-window approximation uses just the spherical dilation log(γ)/3 and a normalized radial Schrödinger–Poisson simulation with the revised length, binding and proper time. It predicts the mixed neutral and charged log shifts relative to charged kinematics as +254 and −443 ppm at ±2%, compared with +222 and −366 ppm. The weak neutral prediction is +116 ppm against +105 measured. These estimates in timewindow.txt give the scale. They are less accurate than the R571 preparation method and do not enter the locked predictions.

## Full harmonic and radial tests

Differentiate the R486 harmonic equations and vary ω to hold cycle action fixed. The neutral share is the neutral derivative divided by the sum of neutral and charged derivatives. For fields I use the weighted radial inner product with that sum as the readout. For the dilation coefficient I use the projection onto −(3/2+r∂r)A₁. The common column is the logarithmic derivative of the RMS radius under changing both speeds.

| Core | Center share | Width share | Dilation share | Common width | Neutral center share in neutral harmonic |
|---|---:|---:|---:|---:|---:|
| mixed .394592 | .50440 | .49610 | .49629 | 3.277 | .68722 |
| pure .394592 | .54455 | .51976 | .52102 | 3.716 | .68302 |
| mixed .407 | .49203 | .48765 | .48780 | 3.434 | .67656 |
| mixed .412 | .50059 | .49953 | .49957 | 3.837 | .67129 |
| mixed .414 | .50026 | .49980 | .49982 | 3.924 | .66882 |

The last two cases approach 1/2, 4 and 2/3 in their respective columns. The .407 second harmonic has a sensitive outer tail, as in R571. The field derivatives need not be parallel at finite binding. Their difference norm divided by sum norm for the first harmonic is .0461 for strong mixed and .0020 at .414. For the second harmonic of strong mixed, that ratio is .183. See shape.txt.

Using the independently simulated R571 radial tangent, project the response of central carrier log amplitude onto a sinusoid at the R513 rest period, removing a linear trend. In t=200…2050 the neutral fraction of the summed sine/cosine coefficient vector is .50100 mixed and .51702 pure. The corresponding mean fractions are .50414 and .54287. With t=1000…6400 the oscillatory shares are .50087, .52114 and .50092 for mixed, pure and weak. The first two weak cycles are insufficient for the shorter fit to carry independent period information. See dynamic.txt.

## Reduced moving test

As a control I solved a three-real-field model with a neutral Y, a complex u, ordinary wave kinetics and interaction m²Y²|u|²/2. Here m²=.1727457514 comes from the minimum internal carrier eigenvalue. The other harmonics and internal force corrections of the original equations are absent. A radial midpoint Newton solver gives equilibrium weights .063400 at .394591845 and .026986 at .407. The subsequent dynamics are axial, with fourth-order centered spatial differences and second-order leapfrog time stepping. Initial data impose the same .5 phase gradient per carrier frequency as R503. I measure the phase slope at interpolated peak and centroid of the on-axis norm. The smaller domain has outer radius 1210 at T=2100, with extra forward padding, and retains the 1/r exterior. Outgoing disturbances from near the origin have insufficient time for a direct reflection to reach the core. There can be pre-existing tail and discretization errors. Enlarging to 1600 reproduced the strong h=2.5 peak results to .001 ppm.

At h=1.5 and dt=.2 over t=200…2050, the ±1% mixed-like neutral and charged preparation remainders are −37.88 and −38.72 ppm. At t=400…2050 they are −38.79 and −40.75 ppm. The simultaneous ±1% residuals are −73.40 and −75.51 ppm. These calculations use the appropriate reduced equilibrium weight and the charged kinematic reference. At h=2, dt=.2 the first two remainders are −37.52 and −38.96 ppm. At h=2.5, dt=.25 and half dt they are respectively (−35.81, −37.86) and (−37.79, −41.17). For the gentler .25 phase kick at the coarser settings I find −9.72 and −11.45 ppm. Numerical changes can be comparable to the strong-case inequality, so this does not resolve a precise continuum split.

The numerical transformation of the common-speed case is also informative. At h=1.5, dt=.2, start 200, the individual half-differences for ±1% changes in the charged radial envelope, neutral radial envelope, phase slope and mesh spacing are −72.54, −1.40, −.41 and +1.05 ppm. Their sum −73.30 is within .10 ppm of the direct common result. At h=2.5, dt=.25 the corresponding terms are −71.15, −1.35, −5.93 and +7.80. Cancellation of mesh and phase-gradient effects masks their separate sizes. 

At weaker binding .407, paired ±1% peak shifts at start 200 give different preparation remainders. At h=2.5 dt=.25 they are −12.32 ppm neutral and −5.82 charged. At h=2 dt=.2 they are −11.75 and −5.91. Halving the time step at h=2.5 gives −12.83 and −9.40. Halving the speed perturbation at h=2.5 dt=.25 gives −12.15 and −5.73 after scaling to ±1%. Extending the fit to t=4150 on twice the domain gives −17.85 and −10.11. The direction of the discrepancy persists, while its magnitude depends on the window and discretization. A common coefficient is not justified at this precision. A long period comparable to the fit window makes the finite-time measurement especially sensitive to phase and initial preparation.

## Common-speed check and finite offsets

R580 is a direct check on the common derivative. Its peak measurements give −128.44 and −128.04 ppm after removing charged kinematics. The prediction from the independent preparation slopes is −145.50 and −152.44. The differences of 17.06 and 24.41 ppm are material. Centroid differences are 17.02 and 24.36 ppm. The linear preparation estimate fails to account for the complete finite ±2% change.

A post-hoc reduced control shows that the common residual changes nonlinearly. For each peak window form y(e)=.01 times the difference between plus and minus measurements divided by e. Then y(.02) is the actual half difference at ±2%, and (4y(.005)−y(.01))/3 estimates its linear part. Results in ppm from curves.txt are

| h | dt | Start | Linear part | ±2% measured | Excess |
|---|---|---|---|---|---|
| 2.5 | .25 | 200 | −149.56 | −123.28 | 26.28 |
| 2.0 | .20 | 200 | −155.39 | −127.11 | 28.28 |
| 1.5 | .20 | 200 | −155.70 | −126.84 | 28.86 |
| 2.5 | .25 | 400 | −154.19 | −121.39 | 32.81 |
| 2.0 | .20 | 400 | −161.33 | −125.96 | 35.37 |
| 1.5 | .20 | 400 | −162.15 | −126.03 | 36.12 |

The finite shifts in the reduced equations are within 2.1 ppm of the corresponding R580 observations at h=1.5. The difference from the local derivative is large enough and of the correct sign to explain the shortfall. This is a mechanism check in another model. A direct smaller-step common-speed derivative in the full model would be needed to isolate its actual curvature.

## Full model split checks

Use the normalized log half difference of each speed pair. “Static” includes the exact charged kinematics relative to the ordinary unit-speed reference. The common preparation term cancels in the linear approximation when we subtract the pairs and divide by the half difference of their k factors. This estimates α independently of the common correction. R557/567 at ±2% give .062969 to .063237 across the two tracks and starts. Changing the initial width by ±.005 in R565/569 gives .062726 to .063473. These are close to .062835, with errors between −.17% and +1.02%. This contrast alone cannot establish the common part of the two shifts.

The ±1% trials complete the registered test. Values in ppm follow the formulas above. Error is observation minus corrected prediction.

| Track | Start | Sector | Observed | Static | Corrected | Error | α from contrast |
|---|---|---|---:|---:|---:|---:|---:|
| Peak | 200 | Neutral | 108.034 | 146.531 | 110.155 | −2.121 | .062490 |
| Peak | 200 | Charged | 2149.433 | 2186.322 | 2149.946 | −.513 | |
| Centroid | 200 | Neutral | 108.040 | 146.600 | 110.228 | −2.188 | .062463 |
| Centroid | 200 | Charged | 2150.497 | 2187.322 | 2150.950 | −.453 | |
| Peak | 400 | Neutral | 107.035 | 146.547 | 108.436 | −1.402 | .062631 |
| Peak | 400 | Charged | 2148.014 | 2186.575 | 2148.464 | −.450 | |
| Centroid | 400 | Neutral | 107.059 | 146.591 | 108.499 | −1.440 | .062616 |
| Centroid | 400 | Charged | 2148.679 | 2187.189 | 2149.097 | −.418 | |

All four contrasts meet the R581 3% relative tolerance, ranging from −.592% to −.325%. Every paired error is smaller with the preparation adjustment. The single-sided errors in scores.csv reach 10.15 ppm neutral and 3.64 ppm charged. The larger individual errors demonstrate cancellation. The measured neutral remainder is more negative by .95 to 1.74 ppm across detectors and windows. This is consistent with approximate equal shares and with separate subleading effects.

**Conclusion.** The same-kick paired contrast isolates the static sensitivity in this example. The size response of a weakly bound Coulomb envelope explains the leading equal shares, and the full experiments test how far that approximation transfers. At larger steps the curvature matters, and at weak binding finite timing windows can break the approximate agreement. These measurements do not determine the velocity law independently of the choice of Hamiltonian.

## Reproduction

Run `sh replay.sh` here with Python, NumPy and SciPy available. It checks the frozen hashes and uses the saved time series, R571 radial derivatives and sibling full-model trajectories. Set RERUN=1 to reproduce the additional reduced CPU simulations on cloudml3 and the local Schrödinger–Poisson histories. See analysis_protocol.md for the sequence of exploratory controls.

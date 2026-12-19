# R613 • Free fall transfers to commuting counters

**The R496 clock effect survives the change of internal law.** On two R609 uniform equilibria and two initial separations, the extra slowdown after accounting for the retarded scalar field is .967–1.027 times the predicted velocity correction. The matched native range is .945–1.109. All primary cases pass the [registered tests](protocol.md). The comparison plot (`transfer.svg`) and measurements (`rates.csv`) cover both laws.

This is evidence against requiring the native noncommuting counter rule for this particular observation. Both constructions retain a massless scalar, the shared nonlinear scaling and a prescribed three-dimensional wave equation. The Abelian comparator was designed to match the linear spectrum and is generally nonlocal in counter space. Nothing here derives the wave speed, a tensor gravitational field, or universal coupling of unrelated matter.

## Reduction and normalization

Write C for the R600 Abelian stiffness and L for copying five counter values over all 25 x,y sites. The x,y-independent Fourier subspace has x and y momenta zero, so the R600 charged-band ordering gives the lowest eigenvalue at each counter momentum. Its five squared masses are 0, b, a, a, b where b = (15−√5−√(70+2√5))/32 = .129194 and a = (5−√5)/16 = .17274575. In particular the two positive masses are .359436 and .415627. The reduced circulant D has first row (.120775901, −.039932443, −.020455508, −.020455508, −.039932443). Then CL = LD. Copying commutes with pointwise multiplication. Therefore the five-field equation

    X_tt = ΔX − X ⊙ D(X²−1)/2

is closed even for the full nonlinearity. The direct matrix check (`check.txt`) gives maximum linear residual 2.32×10⁻¹⁵ and a random cubic residual 1.99×10⁻¹⁵. The same linear test with native stiffness differs by .1292. The binary R609 inputs differ across replicated sites by at most 2.1×10⁻¹¹. We use the first five fields, hence exactly the uniform sector after projection. Restriction suppresses all nonuniform perturbations. No stability conclusion about those perturbations follows.

With g=X²−1 the potential density is the counter average of g⊙Dg divided by eight. The kinetic and gradient averages have their usual factor one half. Replication changes neither the average nor the scalar pole. The charge A is the average of −r⟨X−1⟩ over r=120–180 as in R496. Using 280–380 changes it by at most 5.4×10⁻⁸. The spherical energy estimate integrates through R=400 with the analytically restored exterior energy 2πA²/R. Independent spline and finite-difference energies agree within .000008.

| R609 input | Frequency | Charge A | Energy | E/(4π)−A |
|---|---:|---:|---:|---:|
| p, pure uniform | .39372522 | 1.45084135 | 18.232167 | .0000284 |
| w, weak uniform | .40682707 | .88788109 | 11.157482 | .0000031 |
| m, mixed uniform | .39387775 | 1.44517878 | 18.161003 | .0000279 |

## Test and direct results

Scale each deviation and radial argument by ρ=1−A_partner/D₀ and initial momentum by ρ² for initial separation D₀. Continue the exterior analytically with −A/r. Superpose the deviations and release from rest without applied forces. The clocks approach each other. The axial and radial boundaries are more than T=1100 from the moving centers throughout this window. The outer edge of the centroid aperture can be closer, so the alternate apertures are a useful check. The same cylinder, fourth-order spatial stencil, leapfrog, counter-2 phase, iterative half-aperture 40 centroid, 41-unit cubic velocity estimate and rest normalization as R496 are used. Each saved track samples every unit of time.

For each receiver on trajectory X(t) solve R=|X(t)−Y(t−R)|. Let β be the component of the partner's retarded velocity toward the receiver. The positive field deficit is S=A_partner √(1−β²)/[(1−β)R]. G is the fitted slope of the integral of −S. K is the slope of the integral of (1−S)(√(1−v²)−1), with receiver velocity v measured from positions. The observed fractional rate change is the slope of the moving phase relative to its own isolated phase, divided by the isolated slope. The ratio (observed−G)/K would be zero with scalar redshift alone. Unity is the prediction with the kinetic term. No fit adjusts either term.

All entries use t=900–1100, h=2, dt=.05, in-phase. Rates are in ppm. The receiver is named first. Like-pair sides agree by reflection. Native A and B correspond to p and w for comparison. The archival 48 native ratios across windows and sides were recovered to 1.6×10⁻¹³.

| D₀ | Pair | G | K | Observed | Residual | Ratio | Native ratio |
|---|---|---:|---:|---:|---:|---:|---:|
| 220 | pp | −7680.20 | −557.74 | −8238.16 | −.23 | 1.0004 | .9996 |
| 220 | pw | −4544.29 | −199.50 | −4749.19 | −5.40 | 1.0270 | 1.1093 |
| 220 | wp | −7438.35 | −536.12 | −7965.43 | +9.04 | .9831 | .9800 |
| 220 | ww | −4408.54 | −192.06 | −4594.27 | +6.34 | .9670 | 1.0449 |
| 260 | pp | −6084.49 | −261.49 | −6346.40 | −.42 | 1.0016 | 1.0023 |
| 260 | pw | −3655.29 | −95.38 | −3751.25 | −.59 | 1.0062 | .9448 |
| 260 | wp | −5980.63 | −255.78 | −6233.69 | +2.72 | .9894 | .9869 |
| 260 | ww | −3594.78 | −93.33 | −3687.40 | +.71 | .9924 | .9883 |

The measured velocity slope divided by the slope of integrated inward A_partner/d(t)² lies between .9795 and 1.0119. The independently measured spatial phase gradient projected on −ω_rest(1−S)v/√(1−v²) gives .9991–1.0004. All primary clocks retain at least .9969 of starting amplitude on the track. The minimum separation remains above 181.

## Sensitivity

* The 700–900 window yields ratios .9730–1.0125. Including half-apertures 30 and 50 in the primary window yields .9666–1.0294.
* At dt=.1 reducing h from 2 to 1.5 changes the primary ratios by at most .00056. Reducing dt from .1 to .05 to .025 at h=2 gives successive ratio changes in the proportion 3.984–4.007, consistent with second-order stepping. The smallest-step range is .9655–1.0257. Quadratic extrapolation for pp gives .99948 and .99994. The last digits are below other uncertainties.
* At D₀=220 and dt=.1, shifts ±1 give .9851–1.0194. Unscaled initial states give .8198–.9182. They retain an extra slowdown with appreciable preparation sensitivity. The mixed-uniform pair at D₀=260, dt=.1 gives 1.0068.

The closest agreements do not establish an exact clock law. The monopole model omits finite extent, source deformations, internal excitation and overlap. The two families have different initial frequencies and charges. The seeded equilibria and prepared scaling are substantive inputs.

## Reproduction

Run check.py and generate.py locally with ../../round408/clocks/.venv/bin/python. These use the R600 matrix, R609 input binaries and R496 kernel and detector code. The generated CUDA kernel replaces only the internal gradient and array sizes. The launch.sh and fine.sh scripts assume the assigned cloudml5 card 2 and a fresh /public-tools/r613 directory. Wait for the initial run.log to reach 36 lines before fine.sh. After eight fine.log lines use pull.sh. The compact directory retains 43 finite runs comprising 9 isolated controls and 34 pair evolutions. Each pair has both sides and three apertures, with positions, velocities, phases, gradients and minimum amplitude ratios. No GPU is needed to reproduce the tables from these records. Run rates.py, verify.py and plot.py from here. Verification (`verify.txt`) includes all timestep and spacing changes. Rates (`rates.txt`) lists the primary and sensitivity measurements in the order observed, G, K, residual in ppm followed by ratio, gradient, acceleration and minimum amplitude.

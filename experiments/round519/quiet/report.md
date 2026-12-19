# R519 • Can pulse shaping remove the errors of a returning clock?

**The field response predicted a common round trip for four preparations, including one held out during pulse selection.** At nominal speed .016, one prescribed sin² pulse train with spacing 525 and duration 180 gave endpoint errors below 3.52% and peak moving discrepancies below 8.41% of kinematic lag for all four E150 paths. A different train selected using only A and B failed on C as forecast. See the [prospective tests](theory.md), four phase histories (`four.svg`) and [reproduction notes](reproduce.md).

The following experiments explain how we arrived at that test. The direct result concerns externally actuated, independently simulated copies of prepared orig states, within an axially symmetric 25-field sector.

## Independent response measurements

Use the R508 native orig profiles A=.394591845 and B=.407, the same drive coupling to all nonzero-counter modes, broad spatial taper 90–120, open-loop prescribed potential zero and no prescribed trajectory. The changing potential does work on the composite clock. The two states are prepared in the same 25-field sector. Outer damping allows long histories on radius and half-length 500, damping from 300. Each run has a matching unforced copy. An independent spherical solver uses radius 600 with damping from 400.

R513 found a slow radial mode by infinitesimally expanding the nonzero-counter envelope at fixed quadratic norm. I measured the same perturbation in paired ±.001 finite differences at rest using the actual R466 states in R508. A second experiment gives a uniform scalar mass-squared impulse of integrated strength ±.0003 through the 90–120 taper, using a sin² envelope of duration 120. Fit the central k=2 coefficient's fractional modulus response and phase response separately to one sinusoid plus a linear trend over 400–4200.

| Profile | Perturbation | Modulus period | R² | Phase period | R² |
|---|---|---:|---:|---:|---:|
| A | Size | 732.12 | .985 | 732.23 | .980 |
| B | Size | 1777.63 | .995 | 1777.05 | .996 |
| A | Scalar | 183.67 | .758 | 183.61 | .841 |
| B | Scalar | 290.90 | .953 | 291.17 | .947 |

R513's longer fits were 731.79 for pure A and 1731.77 for a mixed B profile. Both profile and window can matter. These are periods of selected response components, with no claim of a single isolated undamped mode.

## Repeating a short trip was unsuccessful

Each programmed round trip uses sin² impulses of unit area and duration D=80 at times 0,120,240 with strengths +1,−2,+1 times λ=γv E/A from R497. At the programmed center Z the drive term in the acceleration vanishes. For one trip the applied acceleration term is λF(t)[z−Z(t)]χδX with Z''=vF and zero initial data. The object need not follow Z. If a radial drive repeats identically with delays 0, TA/2, TB/2, (TA+TB)/2, its Fourier amplitude acquires the factor cos(πTA/(2T)) cos(πTB/(2T)) in magnitude. The programmed gradient, offset and quadratic combinations have these nulls when the four copies do not overlap. A control holds the first and last pulse and total amount of forcing fixed but changes the intermediate delays. Actual work and instantaneous internal excitation are unconstrained.

At target .04 the four trips start at 0,366,889,1255. The control uses 0,615,935,1255. Both clocks missed the spatial return criterion of displacement below .01 initial axial RMS. During the 60 units ending 120 after release, the designed A/B displacement errors reached .583/.0856 RMS and speeds .0123/.00299. Corresponding control displacement errors were .217/.0205 RMS. At the fixed origin after 120 the timing errors relative to the predicted path lag were −307%/−63% vs −504%/−16%. Even on the moving energy centroid, which avoids reading a displaced part of the body, they were −340%/−64% vs −525%/−15%. For A the amplitude signal after release also had strong broadband components, so fitting a small collection of modes gave an inadequate description.

An independent radial test of the same four trips used just the scalar offset λF Z at rest. Fitting the two radial frequencies plus affine terms through 100–2100 after release, A's slow modulus response shrank from .0143 to .00625. Its fast response rose from .0472 to .0823. B's slow response changed from .00302 to .00294. This already suggested that simultaneous suppression of two slow frequencies would be insufficient.

The second design used eight trips at .02 with balanced polarities +−−+−++− and delays minimizing Fourier amplitude for **even** effects at all four periods. All four normalized weights were below .005 versus above .27 in the time-matched control. This treatment leaves the linear odd dipole forcing. B's slow fractional modulus amplitude after release fell from .0313 to .00606, and its phase errors at +120 from −122% to −21%. But A's slow amplitude rose .00803 to .0201 and fast amplitude rose .00219 to .125. The timing error changed from −68% to −614%. Neither experiment supports clean joint reunion. I skipped the conditional higher speed echo after seeing the strong disturbance already present. A single return with distributed pulses separates the role of the drive spectrum from repeated recoil and drift.

## Linear dipole probe

A central gradient has odd spatial parity. At first order it can excite an internal dipole even when coupling to the radial size mode vanishes. Apply a single D=120 kick, target .002, and fit the difference between the on-axis intensity peak and the volume energy center E150 over t=220–3500. A gives period 312.54, amplitude .02708 and R²=.864. B gives 393.78, .02685 and .906. Replacing peak by line centroid yields 312.50 and 393.06 with R²=.997 and .919. The I−E150 signal is far smaller for A. Thus the substantial peak motion does not track the motion of the bulk energy. Across the nonlinear four-trip cases B retains the same order of peak wobble period, while A shows additional and shifted components.

### Validation of repeated-trip failures

Changing dt=.05 to .025 while increasing L=500 to 700 changes the four-trip designed return's +120 displacement errors from .583/.0856 RMS to .583/.0866 and timing errors −307%/−63% to −309%/−61%. The failures are robust.

## Single return with a distributed pulse

A unit-area sin² pulse D=160 is copied at delays 0,156,197,353 with equal weight .25, zeroing its linear Fourier response at T=312 and 394. Return pulses use the same base envelope with multipliers +1,−2,+1 at 0,700,1400. The prescribed scalar zero follows the double time integral of this exact force profile times v=.02. Both controls have the same integrated strengths and time of release as the designed pulse. One uses D=513, the full support. The second uses D=160 beginning at 353. A single moving copy is compared to a separate, identical, unforced simulation.

On the line-intensity centroid minus E150, a fixed-frequency fit gives the following amplitudes 100–2100 after release. The predictions scale the complex oscillatory part of the weak-kick probe by the ratio of the full programmed acceleration Fourier coefficients at the respective fitted peak periods 312.54 and 393.78. They carry no free fit to the returning trajectory.

| Pulse | Predicted A | Observed A | Predicted B | Observed B |
|---|---:|---:|---:|---:|
| D160 delayed | .2922 | .2809 | .2311 | .2365 |
| D513 | .03587 | .03364 | .07341 | .07640 |
| Four delayed copies | .00031 | .00131 | .000064 | .00644 |

The linear calculation predicts the ordering and larger amplitudes. Residual amplitudes in the near-null cases exceed the predictions. Suppressing a chosen dipole strongly does not guarantee accurate cumulative timing. With the initial absorber at 300–500, +120 E150 path errors are 6.45% and .24% for D160, 18.94% and 8.58% for D513, and 18.38% and 7.24% for the four-copy design. The most disturbed D160 drive is the closest to the path prediction here. D160 errors change to 13.38% and 3.10% after +2100. The most direct scalar-offset estimate from mismatch between E150 and the programmed potential zero is only .14 and .15 mrad for the shaped case. Measured accumulated phase errors at +120 are about 14 and 5.7 mrad.

The absorber in these initial runs can itself bias the path. The following tests address its size before using spatial return errors.

## A finite absorbing shell can spoil a return

A displaced clock has a long-range neutral field. Damping the time derivative of the entire field in the outer shell also damps the evolving 1/r tail. The direct field of a source with prescribed position Z, velocity U, acceleration a and rest monopole Q gives these leading perturbations relative to the unperturbed tail,

    δφ₀ = Q [U²/2 − (Z²)''/6] / r
    δφ₁ = −Q cosθ [Z/r² + U/r]

evaluated at t−r. These follow by expanding the retarded Green function through the second moment of the source and using the proper-time weight 1−U²/2. They assume fixed charge and omit the higher multipoles. For the shell with damping coefficient g, solve the spherical ℓ=0 and 1 wave equations for the reflected perturbations with added source −g ∂t δφ and fixed total field at the outer edge. Integrating minus the reflected scalar gradient twice predicts the trajectory perturbation. A matched shell damps the difference from the predicted retarded velocity and sets its outer two layers to the predicted field. Only the explicitly programmed Z enters this correction. Inside the shell evolution is unchanged. This uses external information and is an approximate boundary condition.

At S=700 and +120, the ℓ=1 calculation predicted position errors −.14561 and −.09108 at L=500 compared with L=1300. Halving radial step changed these predictions by less than 10⁻⁶. The actual errors were −.14125 and −.08867, within 3.1%. A simple second-order estimate of the relative phase bias including the drive offset from this displacement gives +1.46 and +.88 percentage points. Observed differences are +1.55 and +.84.

| Domain | A final E150 position | B final E150 position | A relative lag error | B relative lag error |
|---|---:|---:|---:|---:|
| L500 ordinary | −.140888 | −.053933 | 18.40% | 7.24% |
| L500 matched | +.000407 | +.034609 | 16.84% | 6.39% |
| L1300 ordinary | +.000357 | +.034737 | 16.85% | 6.40% |

These entries evaluate the exact same t=2033 endpoint including one-sided derivative and spline conventions. In the larger domain the shell starts at 1100. In the underlying continuum an emitted perturbation cannot reach that shell and return to the origin by t=2033. The matched result passes both prespecified comparisons to that larger domain. Controlling finite-domain history resolves A's spatial failure. The remaining timing error survives.

## Six measured frequencies on a single longer journey

A second pulse uses delays from the six periods 312,394,732,1778,184,290. Convolve the D=160 base envelope with six half-period doublets (weights 1/2,1/2). The 64 terms span 2005 units. Apply at 0,2100,4200 with programmed speed .008. Release occurs at 6205. The measured trajectory still comes entirely from evolved fields. Both clocks exceed the minimum separation .2 initial axial RMS. On the measured E150 paths with a matched shell at L=500 they travel 1.16/.75 RMS and return with errors .00017/.00204 RMS. The final 60 speeds remain below 2.2×10⁻⁶.

At +120 the integrated measured paths predict lags .03070 and .03184 radians. The relative lag deficits are **7.26% and 7.38%**, with means 7.24% and 7.33%. The largest instantaneous timing errors over the entire journey, divided by the final lags, are 7.30% and 7.38%. At +2100 the errors reach 10.24% and 13.59%. This is a finite-time precision result within the externally driven sector. The same run with ordinary L500 damping returns .104/.041 RMS away from the origin with timing errors 15.38%/12.75%. The outer field treatment matters strongly in this comparison.

The equal-support D=2005 single smooth control in the same matched L500 box gives 10.65% and 6.71%. Thus the six-mode design improves A and modestly worsens B. It suppresses B's post-release slow fractional modulus response from .000510 to .0000864. The A change is smaller, from .0000321 to .0000271. The observed joint success does not mean that every Fourier notch was needed or that removing all the selected oscillations would make the clock exact.

[Second-order field response and prospective tests](theory.md) give a more direct way to choose a pulse, accounting for the dipole trajectory and the scalar phase response together. Parameter sweep (`landscape.svg`) shows the forecast dependence on spacing and duration.

The single delayed D=160 control at S=2100, using ordinary damping, had small apparent endpoint errors of 5.89% and 5.37% but missed the spatial criterion at .0791/.0294 axial RMS. On the S=700 dipole test an intermediate L=800 gives positions −.03380 and +.01337 compared with .00036 and .03474 on L=1300. The independent reflected dipole estimate is −.03401/−.02127 relative to the large domain. The measured differences are −.03416/−.02137.

Reproduction details are in [reproduce.md](reproduce.md).

The L=700 replication of the matched six-mode pulse gives endpoint residuals 7.44% and 7.48%, peak errors 7.48% and 7.48%, maximum offsets .00016 and .00209 RMS, preserving the +120 joint result. The longer L=500 free evolution shows that neither clock stays inside the 10% band indefinitely.

The [speed transfer test](speed/report.md) keeps the selected drive fixed. Lowering the speed from .016 to .008 reduces the absolute phase discrepancy approximately fourfold while preserving a substantial fraction of the lag. At .032 all four clocks pass timing and two miss spatial reunion.

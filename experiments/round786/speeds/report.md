# R786 · Does the rotating W profile move with the neutral wave?

**Projecting the actual W launch predicts a larger acceleration in the XY material. The predicted enhancement over the tour is 6.31%, versus 4.38% measured.** Dividing by the independently measured clock shift changes that comparison to 4.48%. Branch splitting and readout sensitivity are large enough to prevent identification of a unique inertia. A particularly close agreement of the absolute XY acceleration with the projected coefficient depends on how the fast oscillatory readout is removed.

[Design](protocol.md) and [forecast](forecast.md) were fixed before reading the late R770/771 data. R769 was already analyzed and the R783 front speeds were known. See hashes (`freeze.sha256`), coefficients (`coefficients.txt`) and forecast output (`forecast.txt`). The estimator follows [R774](../../round774/late/report.md). The secondary harmonic and filter tests below were motivated by the observed residuals.

## Material and carrier calculation

Use the 125-label W input from [R769](../../round769/distances/init.py), including the spatial taper over radii 80–96 after scaling by c=.71276819 and removal of the neutral initial data. For harmonic m, build the complex internal vector a_m(r) from its thirteen tabulated amplitudes with the actual counter factor exp(4πimz/5) and opposite-index lookup. Form the period-averaged kinetic covariance proportional to m² ∫ Re(a_m a_m*) r² dr, normalized to unit total trace. This is a continuum radial launch weight. It does not model changes after emission.

The fundamental holds 99.8002% of the oscillatory kinetic weight. Its projection onto the 14-dimensional mass eigenspace μ=.1727457514 of M=L/8 holds **99.8001%** of total weight. The projected covariance has two eigenvalues .499000665 each. The graph mass frequency √μ=.415627 lies above the nonlinear carrier .407. The time evolution and rest energy of a bound clock do not follow from a linear plane-wave spectrum alone.

At vanishing layer spacing the coefficient per label is the harmonic stiffness b_g=1/mean_j(1/d_jg). The simplest species prediction weights these coefficients with the fundamental kinetic diagonal. At finite h expand the Bloch eigenproblem around the carrier eigenspace with orthonormal basis V. The first-order corrector lies at nonzero spatial harmonics. For a carrier polarization v=Vw the curvature matrix K_μ is given by

    wᵀK_μw = min_χ mean_j [Σ_g d_jg (v_g + Δχ_jg)² + h² χ_jᵀ(M−μI)χ_j].

χ has zero spatial mean per label. The mass subtraction comes from normalization of the perturbation of the eigenvector. The eigenvalues of K_μ give the coefficients of k² in ω²=μ+K_branch k²+… . For μ=0 this recovers [R777](../../round777/null/report.md). The constrained Hessian is positive for the carrier in all tables used here. At .04 a lower bound on its spatial term divided by h² is .70244, .17743 and 60.34956 respectively, each larger than μ. This bound uses the smallest nonzero eigenvalue of each separate label chain. Extending this minimum to a folded band without a gap would require rechecking positivity.

Project the fundamental covariance into the eigenspace, then into the stiffness eigenvectors to obtain normalized weights w_j. For an assumed coherent common tilt, take B=Σw_j K_j. If independent modes share the velocity with inertia proportional to weight divided by stiffness, take B=1/Σ(w_j/K_j). These are models for Q/I suggested by [R705](../../round705/split/report.md). Neither is an exact moving tangent for a coupled nonlinear medium with split speeds. In particular the scalar dressing and emitted waves carry momentum. Branch RMS is the weighted root mean square difference between √K_j and √B of the coherent model.

| Layout at h=.04 | Neutral | Species as h→0 | Coherent | Independent | Branch RMS |
|---|---:|---:|---:|---:|---:|
| Tour | .715474 | .712768 | .714795 | .714794 | .000456 |
| Rotor | .716661 | .712768 | .715142 | .715141 | .000622 |
| XY | .739786 | .736818 | .737011 | .733863 | .034517 |

The XY carrier branch speeds range from .69447 to .79643. Varying the radial cutoff between 32 and 240 changes the species result by under .000005. Resolving the actual internal polarization matters more than cutoff choice. The XY coherent coefficient gives speed .736858 at .02 and .736807 at h→0, while the neutral speeds are .739559 and .739483. See mode weights (`modes.txt`) and cutoff and wavelength sensitivities (`sensitivity.txt`).

## Pair response

Use the R36 closure y and fit a quadratic plus quadratically modulated sinusoids at twice the mean measured pair phase on 560–760. Let E[f] denote applying that same linear acceleration estimator to a double time integral of f. Report

    B_inferred/c² = fitted acceleration / E[2 c³ Q / (D−y)²],   Q=.8879636368.

This assumes unchanged monopole strength cQ. In a static scalar equation with transverse stiffness c² and axial stiffness u², the point Green function on the axis is proportional to 1/(c²D) independently of u. This justifies keeping the geometric factor fixed if total source strength stays fixed. Actual source restructuring, retardation and force transfer remain unmodeled.

| Layout | Mean inferred B/c² | Coherent prediction | Neutral prediction | RMS error coherent | RMS error neutral |
|---|---:|---:|---:|---:|---:|
| Tour | 1.02390 | 1.00569 | 1.00761 | 1.88% | 1.69% |
| Rotor | 1.01966 | 1.00667 | 1.01095 | 1.95% | 1.69% |
| XY | 1.06875 | 1.06918 | 1.07725 | .21% | .82% |

Mean of the seven distance-matched XY/tour ratios is 1.04382 with standard deviation .00489. The coherent model gives 1.06313 and the independent model 1.05407. RMS relative errors are 1.87%, 1.08%, 2.41% and 4.41% for coherent, independent, neutral and unchanged speeds respectively. The rotor/tour comparison is .99592 with standard deviation .01708 versus 1.00097 coherent. Its changes are smaller than the spread. These standard deviations describe variation with distance, including systematic effects.

Without correcting the separation, the XY/tour acceleration ratio averages 1.04501. To vary the source assumption, replace cQ by the observed phase-rate deficit times effective separation, using the reciprocal of the slope-weighted mean of 1/(D−y). The XY/tour coefficients average 1.04289 for raw phase, 1.04475 for isolated-clock age inversion and 1.04016 for the central scalar depression in place of phase. Adjacent-distance age-gradient normalization as in [R776](../../round776/gradient/report.md) gives 1.04295. This last comparison approximates a spatial gradient by changing the simulation geometry. The central scalar includes the receiver's own field and the clock rates include motion. None of these is a clean measurement of the incident gradient. See scores (`scores.txt`).

## Measurement sensitivity

* Apertures 28,36,42 and starts 560,600 give mean XY/tour ratios 1.04179–1.05293. XY's isolated central norm ends at .935 of launch and its width at 1.072. Tour and rotor widths remain within .006 of launch.
* With constant amplitude sinusoids at twice the isolated frequency as in R771's original fit, the mean XY coefficient becomes 1.01545 or .94609 for the two starts, compared with 1.06875 and 1.06846 after modulation. The former fit is strongly sensitive to the endpoint. Raising the pair-phase envelope degree to four changes each 560–760 estimate by at most .00135. See controls (`controls.txt`).
* The instantaneous phase itself contains fast harmonics. Replacing it by a cubic trend and fitting modulated second and fourth harmonics gives **1.07568** for XY and changes tour and rotor by under .0001. The average XY displacement residual RMS drops from .000720 to .000412. A Gaussian lowpass on 580–740 gives 1.07334 versus pair phase 1.06614 on the same interior, and repeated eight-frame smoothing gives a similar shift. This systematic uncertainty approaches the entire coherent–neutral difference .00807. See harmonic (`harmonic.txt`) and box-filter (`notch.txt`) checks.

The XY result supports an enhanced response. Selecting a preferred projection from the absolute .21% residual would ignore comparable estimator dependence and the larger baseline errors in the balanced layouts.

## Moving-clock check

A separate full-profile calculation (`boost.txt`) for the R787 preparations at XY h=.02 gives coherent speeds .736858, .736863 and .739533 for W, M and P. The corresponding independent-branch estimates are .733709, .733739 and .737089. At W's actual launch wave number k=.407/(√3 c), the homogenized free linear branches give mean group velocity .51648c and RMS frequency spread .01502. A simple tilt estimate gives .53437c. The group calculation ignores binding. The tilt estimate assumes the imposed ratio of spatial to temporal phase gradient survives release. Neither substitutes for measuring velocity and retention in R787. The finite-k calculation uses h→0 axial species stiffnesses. It does not resolve finite-period band crossings.

Replay with `sh replay.sh`. All inputs are local. The original forecast hashes precede the late scoring and the separate boost hashes (`boost.sha256`) precede reading any R787 histories.

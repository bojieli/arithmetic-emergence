# R1087 · Free angular disturbances on a formed Gaussian core

**Neither of the two shape probes reached the tenfold growth criterion.** After the initial release, both left sizable angular motion near the core for 40,000 time units. The degree-three signal inside radius 100 was 1.82 times stronger in the last window than the first, while the signal inside 300 weakened. The field in the inner aperture can regain intensity without net amplification across the larger region.

## Relation to prior stability tests

- [R654](../../round654/formation/report.md) evolved the selected E14 rotating Gaussian on the original 125-field radial reduction. The 10M retention of .9932 is relative to energy in the assembled core at 30–40k. It represents about .803 of the launch energy. R658–R665 tested internal orientation and noise in spherical symmetry. [R704](../../round704/full/report.md) allowed internal W dependence, still in radial geometry.
- [R673](../../round673/open/report.md) and [R675](../../round675/open/report.md) deformed the initial cloud along two axes in a Cartesian octant. [R690](../../round690/full/report.md), [R698](../../round698/full/report.md) and [R700](../../round700/full/report.md) removed the three mirrors and added odd contamination. These nonlinear tests found concentration and partial shape recovery through t=40k. A previous free pulse in the initial cloud can disperse during assembly. Here the disturbance first enters at t=30k.
- [R930](../../round930/quadrupole/report.md) studied quadrupolar scattering and identified a stencil failure in one formulation. [R976](../../round976/stationary/report.md) and [R984](../../round984/stretch/report.md) used driven angular responses on prepared profiles. R1087 probes free perturbations using the transformed radial displacement with the centrifugal term kept explicit.

## Model and checks

Read the exact R654 launch (`../../round654/formation/gaussian_1e-05.bin`), including the archived perturbation. Evolve u=r(X−1) on the original unpinned radial equation with graph M, common cubic velocity damping beyond r=400 and reflection at 800. Space uses a fourth-order five-point derivative and time uses centered leapfrog. The primary grid h=2, dt=.2 subsamples the archived arrays. The [protocol](protocol.md) specifies an archive check and [additional tests](extra.md) address the aperture contrast and numerical sensitivity.

For an angular harmonic of degree ℓ let v=rδXℓ. On the evolving background X, the undamped interior equation is

    v_tt = v_rr − ℓ(ℓ+1)v/r² − ½ v M(X²) − X M(Xv).

Products are componentwise. Every m shares this equation because the background and radial damping are isotropic. Use v(0)=0 and v(−h)=(−1)^(ℓ+1)v(h). The discrete angular operator annihilates the regular leading term r^(ℓ+1) exactly in polynomial checks (`checks.log`) for ℓ=1,2,3. A centered variation of the direct force on random fields agrees with the analytic derivative to relative error 2.3×10⁻¹¹ at increment 10⁻⁵. The [solver](angular.cpp) retains all 125 internal labels. The W-uniform reduction, chosen internal rotation, specific noise, spherical base and finite damping layer remain assumptions.

At 30k seed the following independent tangent trajectories.

- **Degree 2.** Apply a radial strain v=(r/30)(u_r−u/r) exp[−(r/150)⁸] at the current and previous time levels. A degree-two harmonic times r∂r is the scalar-field variation under an infinitesimal traceless linear deformation before tapering. The taper confines the change to the central region.
- **Degree 3.** Use radial envelope r(r/30)³ exp[−r²/(2·25²)] with independent displacement and velocity polarizations drawn with seed 1087 in the 14-dimensional lowest massive block μ=.1727457514. Normalize them to lengths 1 and .41562694. Its free control evolves the two scalar radial amplitudes in that block. The graph-eigenvector residual is below 2×10⁻¹⁶.
- **Degree 1.** Apply the same derivative as degree two without the r/30 factor. A translation of an isolated continuum solution yields the exact derivative mode. Truncating the translation and using a fixed sponge both break that identity.

The narrow profiles are zeroed beyond r=260. Free propagation uses M alone in the vacuum force derivative, retaining the same centrifugal term and boundary. Degree two matches both launch time levels. The centered velocity includes each evolution's acceleration, so the initial norm differs by .003%. The measured amplitude inside R is the square root of (4πh/125)Σᵢ,g [v²+6.25 v_t²]. This positive phase-space diagnostic follows R654's carrier scale and is not a conserved energy. Perturbation size is arbitrary in a linear tangent equation. Each trajectory is normalized at launch. Windows are half-open with 50-unit sampling.

## Primary measurements

| Probe | R100 fraction 30–35k | R100 fraction 65–70k | Late/early R100 | Late/early R300 | Peak R100 fraction |
|---|---:|---:|---:|---:|---:|
| Degree 2 | .42089 | .37525 | .892 | .800 | 1.000 |
| Degree 2 free | .02511 | .00123 | .049 | .034 | 1.000 |
| Degree 3 | .17436 | .31790 | 1.823 | .662 | 1.008 |
| Tapered degree 1 | .75252 | .19200 | .255 | .256 | 1.000 |

The late free degree-three fraction is .000041. Both shape probes retain orders of magnitude more central amplitude than free propagation. This observation alone cannot separate bound modes, quasi-bound oscillations, repeatedly returning waves and finite-domain artifacts. The degree-three R100 medians in four consecutive 10k windows are .234, .299, .242 and .287 of launch, versus .492, .539, .492 and .509 at R300. Short-window gain is sensitive to the choice of window. Complete block statistics and slopes (`results.log`).

![Angular amplitudes and radial redistribution](response.svg)

## Longer follow-up on the odd angular mode

The 1.82 ratio prompted a continuation through 150k, 120k after the degree-three disturbance. The extension reproduces the 70k trace at every saved sample. **Median R100 amplitude over 130–150k is .945 times its value over 40–60k.** The corresponding R50 and R300 ratios are .882 and .931. R300 retains .475 of launch in the last 5k. The R100 logarithmic slope fitted over 40–150k is −4.36×10⁻⁷, changing to +5.87×10⁻⁸ over 70–150k. The sign is unreliable at this precision. The instantaneous R100 amplitude never exceeds 1.008 times its initial value at the recorded cadence. Mean background E100 ranges from 11.291 to 11.408 in successive 10k windows. Full measurements (`long.log`).

The [exploratory periodic fit](trend.md) to squared R100 amplitude gives periods 9401 over 40–100k and 9415 over 100–150k. A linear trend plus one sinusoid fitted on the earlier segment gives .0117 RMS error on the later one, versus .0363 for its training mean, in squared launch-amplitude units. The split was chosen after partial inspection of the continuation. A recurring modulation fits these data better than inferring a growing angular instability from a short rise. This does not identify a normal mode or exclude reflections and slow instabilities. Fit diagnostics (`beat.log`).

## Accuracy and limitations

On the R654 grid h=1 and dt=.05, all 81 samples through 40k match the archived E50,100,150 within 6.23×10⁻¹¹ after including 4π. At h=2 and dt=.2 the corresponding maximum absolute errors through 70k are .560, .066 and .036. E100 averaged over 30–40k agrees closely between grids (11.344313 vs 11.344300), while the quadrupole amplitude differs more. At R100, the fine-grid medians relative to launch are .397 and .374 in the first and second 5k, compared with .421 and .406 at the coarser resolution. This joint refinement covers the initial 10k of the degree-two response. There is no spatial convergence check on the degree-three late modulation.

The degree-one displacement stays aligned with the instantaneous radial derivative (minimum cosine .99816), yet its late/early phase-space amplitude ratio is .255. Halving dt gives .265. Widening the initial taper to retain the whole profile through radius 600 gives .537 and a minimum cosine of .99997. This is significant amplitude drift in a mode that would be neutral for a true translation in infinite space. The shape agreement checks the angular implementation, while the amplitude sensitivity limits quantitative damping claims. Radial discretization, a taper-induced velocity shift and the nontranslation-invariant sponge can all contribute. Validation (`validation.log`).

The observed persistence concerns one post-assembly shape deformation and one independent odd polarization. In particular it is neither an upper bound on the maximal tangent gain nor evidence for an attracting spherical profile. Long-lived residual angular motion is compatible with the earlier full-cube runs. No finite-amplitude angular backreaction, nonuniform W perturbation or larger-domain check was included. A useful next discriminant is to repeat the 9400-unit modulation measurement with an expanded domain, a second polarization and a finer mesh before treating the recurrence as an internal property of the core.

## Reproduction

Run `sh replay.sh` from this directory using clang++, NumPy and SciPy. It uses up to three local CPU processes. Each text row contains time, background E50, E100, E150, tangent amplitudes at 50, 100 and 300, displacement cosine with the instantaneous gradient within radius 100, and its gradient norm. The separate free degree-three data (`free3.csv`) contain time and the three amplitudes. The extra degree-three history (`octupole.dat`) uses the same format as the main runs. No remote compute or GPU access was used.

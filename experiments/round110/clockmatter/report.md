# The unsaturated reciprocal coupling destroys the strong moving core

The R96 launch with amplitude 70 fails the R110 survival test at **tick 53, T=10.6**, for both signs of γ=.001. The original motion test extended to tick 7,232. Here the peak field exceeds 10⁶ by tick 53 both on 500²×1000 and on 540²×1360 with five counters per site. Reducing the integration step by eight at fixed spatial spacing changes the crossing time by 1.4%. The effect persists in three dimensions and at both signs. A numerical threshold crossing gives no proof of a continuum singularity.

## Reproduction and definitions

[Protocol](protocol.md), [size check](small.md), [causal controls](controls.md). We used the same two-slice launch as [R96](../../round96/core/report.md). The unit X,Y,W moves weigh κ=.20890894205034952 and the corresponding five-step moves weigh one. The positive Laplacian L sums weighted center minus neighbor differences. Moving along Y by one increments the counter by x modulo five. X and W leave it unchanged. Let P average over the five counters, Q=I−P, w=Qu, C=12(1+κ), T=I−L/C and S=TPu. P, T and L commute. Write δ for the time step and f(u)=u(.1 log(max(u²,10⁻¹⁰⁰))−1). Except for step refinements δ=.2.

    (u_next − 2u + u_prev)/δ² = f(u) − Lu + γ[T P(w Lw) + S Lw + L(Sw)].

The added terms are the negative gradient of −γ ⟨Sw,Lw⟩. Products inside the fields are pointwise. The charged part has zero counter average. For fixed, spatially uniform S, the charged gradient energy becomes ½(1−2γS)⟨w,Lw⟩. At launch S=0 to roundoff and the spatially averaged added acceleration is γ mean(w Lw). At full size the predicted first positive mean displacement .000961087824314 agrees with the measurement to 4×10⁻¹⁷ absolute. The sign reverses at negative γ, tending to make γS positive in either case. A purely neutral checker has no extra force.

The R96 observables are computed on the entire periodic volume. Center is the circular mean of axial position weighted by counter variance, then unwrapped. Widths use variance-weighted RMS transverse distance from the axis and shortest axial distance from the center. Amplitude is the magnitude of the first counter harmonic projected on the five-site cell through the center with cubic axial interpolation. The signed action density uses .16 Im(Hₙ conj(Hₙ₋₁))/δ, Hₙ=Σ uₙ(z) exp(2πiz/5) over counters. Core action integrates it in the moving cylinder of radius and half-length twice the launch width and divides by initial total action. This projection can exceed one, change sign and ignore other modes. It is neither a probability nor a conserved energy. Velocity uses unwrapped endpoint displacement over the final quarter. Neutral statistics are for Pu minus the freely iterated checker, and a spatial average can be diluted by volume.

## Strong launch and controls

At the full launch, peak |u| crosses 200 at T=1.6 and 1000 at T=9.0, then reaches 1.7850×10⁸ or 1.7153×10⁸ for positive or negative γ at the guard. At T=8 the positive signed core action ratio was still .9764 but central amplitude was .7137 and the maximum neutral deviation had risen to 498.9. A single retained signed integral is a poor stability test. Both larger-volume peaks agree with the smaller reference to the printed precision. The 320²×640 positive control reproduces the crossing, as does the artificially truncated 120²×240 case. The last box does not fit the diagnostic aperture.

For an instantaneous instability diagnostic vary two counters at one visible site by +1 and −1. The Rayleigh quotient of the potential Hessian in this direction is C(1−2γS)/2 minus the average f′ of the two counters. Maximizing the average at each site gives a witness of a negative curvature direction by T=8 at both signs on 320²×640. The first 2γS>1 occurs at T=8.2. This witness neither proves a growing mode over time nor excludes earlier negative directions.

| Step δ | First negative witness | First 2γS>1 | Peak crosses 10⁶ |
|---:|---:|---:|---:|
| .2 | 8.0 | 8.2 | 10.6 |
| .1 | 8.3 | 8.5 | 10.7 |
| .05 | 8.3 | 8.55 | 10.75 |
| .025 | 8.325 | 8.575 | 10.75 |

Both signs give the same times. For refinements we matched centered physical velocity within each law per [controls](controls.md). Spatial spacing stayed fixed. The tuned discrete checker was not retuned for other δ.

Removing the new neutral source and keeping only the charged response kept peak magnitude below 160 through T=16. The source alone produced peaks around 17,570 at δ=.2 and 10,400 at .05. These one-way modifications lose reciprocity. Their comparison implicates both the neutral excursion and its feedback in the rapid amplification. Adding γ²⟨Sw,L(Sw)⟩/2 completes the charged gradient energy to a nonnegative square. The prediction that this would avoid the guard through T=16 **failed at δ=.2**, where both signs cross at T=15.4. At δ=.05 peaks near 7,960 were below the guard through T=16. This difference cautions against a step-independent claim for the square completion. The log onsite energy itself is unbounded below.

## Weak launch

The amplitude-.2 pair met the short-time closeness test. Through tick 128 the greatest difference from zero coupling in either run was 1.41×10⁻⁷ in normalized core, 2.08×10⁻⁵ in normalized central amplitude and 2.05×10⁻⁵ physical units in unwrapped position. The nearly sign-symmetric projected dynamics contrast with opposite neutral displacements.

At tick 7,232 the two weak runs had projected core .0854011 and total projected action .999999983, transverse RMS 4.03158 and axial RMS 3.56528 times launch. Last-quarter velocity was −.211227 versus −.211123 initially. The neutral mean reached ±.201202. The strong amplification mechanism is amplitude-dependent. Preserving the total projected action is compatible with very little action being left in the moving aperture.

The normalized amplitudes in the two weak runs differed by .000040 at the endpoint. These amplitudes are projected on the central cell and then interpolated in the axial direction. Small differences can therefore coexist with nearly identical volume diagnostics. We have no justification for an exact sign symmetry of this measurement on a nonzero checker.

## Verification and scope

Fresh strong and weak zero-coupling references reproduced all 13 shared raw columns exactly on each of 905 common observations against the respective archived R96 runs. Their endpoint projected cores were .81657 and .08561, central amplitudes .90365 and .12731, and last-quarter velocities −.17110 and −.21131. Dispersion of the weak packet therefore predates the additional interaction. At strong amplitude the survival contrast is decisive. There is no late-time comparison available for either sign of the failed reciprocal run.

The separate [potential audit](audit.py) checked centered directional derivatives for the original and square formulations on three random mixed states apiece, with error below 3.5×10⁻¹⁰ divided by max(1, |finite difference|). The completed-square energy identity held to 8.4×10⁻¹⁷ relative to the unmodified charged Dirichlet form. The audit also includes the later saturating and filtered models for comparison. See [replay](replay.md) and results (`results.json`). The [saturation follow-up](../../round113/filtered/report.md) and [positive bond study](../../round115/strong/report.md) change the interaction. Their outcomes cannot establish stability of the original unsaturated equation.

# The central wave survives longer than its first harmonic

## A control that passes

The two shorter damping tests in [round 96](../../round96/core/report.md) and [round 98](../../round98/clearance/report.md) failed their weak clearance target. The [linear envelope calculation](../../round98/absorber/report.md) suggested a gentler layer and a longer observation. We fixed the new layer and tests in the [protocol](protocol.md). All three launches use the same tuned checkerboard, a 500×500×1000 periodic grid, five counter states and a duration of 14,464 ticks or T=2892.8. Every eight ticks the outer layer uses the previous observed center to attenuate disturbances away from the aperture. The interior follows the original rule.

For the weak control the independent approximation predicted 20.290% of initial projected action remaining across the volume, 5.264% in the core, and 9.699% of initial central amplitude. The microscopic numerical experiment gave 20.321%, 5.225% and 9.711%. Both amplitudes agree with the corresponding periodic controls through T=180.8 to within .00007 in normalized central signal and enclosed action. The new calibration passes. This establishes effective clearance for the weak launch with the specified observation time. It leaves possible changes to the strong wave from the layer.

## How the core loses projected action

The amplitude-70 packet retains 81.65% of initial first-harmonic action inside a moving cylinder of radius and half-length 19 at T=1446.4. By T=2169.6 it retains 67.64%, falling to 33.45% at the end. Its late density overlap with the midpoint remains above .979. Its final central signal is only 52.67% of launch. The shape of the normalized density therefore gives an incomplete picture.

Write Zⱼ=(2/5)Σₖ uₖ exp(−2πijk/5), for harmonics j=1,2. For five real counter values at a site the observable contrast satisfies

    M = Σₖ (uₖ − mean u)² = (5/2)(|Z₁|²+|Z₂|²).

Over the last quarter, the change of first-harmonic action in the moving core decomposes according to the [exact balance](../../round96/core/methods.md). Normalized by its initial whole-volume value, the decrease is .34191. The nonlinear source contributes .33322 and net outward transport contributes .00869. Thus 97.5% of this signed decrease arises from the nonlinear source, while outward and inward flows can partially cancel. The sum of absolute cycle transport increments is .05261.

Independently, the whole-volume second harmonic of counter contrast rises from .0045 to .0393 to .1645 of initial contrast at the three observations above. Its final share of remaining contrast is 29.05%. The first harmonic falls from .8922 to .7639 to .4019. These quantities are squared amplitudes. They cannot be equated with the action balance or treated as a measured energy conversion.

![Core first-harmonic action and whole-volume second-harmonic contrast](conversion.svg)

## Does a change of phase explain the result?

The axial gradient first measured in [round 97](../../round97/translation/report.md) now falls to .08738 per site. With the initial phase gradient the linear group velocity is −.21112. Inserting the changing measured gradient gives −.12468 for the last quarter, against −.13925 from the composite counter-contrast centroid. The gradient correction improves the calculation but its residual is larger than in the shorter observations.

A [passive measurement](phase.md) records the complex two-slice inner product separately by axial slice. Before summing, we rotate each contribution by exp[−i(qₜ−qᵣ)j], using its signed axial distance j in sites and the difference from the reference gradient. This comparison removes the measured linear phase mismatch. The end correlation with the midpoint field rises from .502 to .898. It remains below .98, and the corrected end residual .507 exceeds .20. Summing the slices without rotation agrees with the independently accumulated uncorrected detector to within 2 × 10⁻¹⁴. The weak control has minimum uncorrected correlation .984 in the final quarter while its signal disperses, another reason to use fixed-amplitude residuals.

## What survives the one-time taper?

The matched copy has its exterior removed once at T=1446.4. This costs 13.50% of initial projected action. At the end its enclosed action, peak and last-quarter velocity are 93.40%, 102.80% and 101.46% of the intact values. All three pass the relative 10% recovery test. Both trajectories lose most of the original projected action in the core. On the trimmed trajectory late nonlinear depletion is .30126 and net outward transport .00501. The agreement therefore describes similar evolution after the disturbance. Neither copy satisfies the original persistence and coherence criteria.

The new experiment isolates a nonlinear contribution that a width or flux test alone could miss. [Round 103](../../round103/periodic/protocol.md) tests whether comparable changes occur in the original periodic system without the outer intervention.

## Replay

Run sh replay.sh in this folder. It verifies the initial code in frozen, the passive detector added before acquisition, and the archived trajectories. The reduction uses Python 3, with the matched periodic controls in round 96. The active acquisition launcher uses phase.sha256 and runs on cloudml GPU 0. Primary, complex correlation and phase-corrected results are stored in results.json and phase.json.

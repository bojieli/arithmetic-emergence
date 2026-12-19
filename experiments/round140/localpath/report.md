# A receiver can follow the local charge flow and read a product

A receiver that sampled only four axial units on either side of its site returned **all 25 products modulo five** in the focused launch. At readout its aperture contained 53.6–53.8% of the packet's signed clock charge and 53.3–53.5% of its projected clock intensity. The largest cumulative timing error from launch through readout was **0.109%** of elapsed proper time or less. All 37 blank controls stayed silent.

The receiver is an algorithm operating on a simulated field. It requires an initial location, local field and momentum measurements, the full 5 × 5 transverse tile and five counters, and a calibrated rest waveform. It neither knows the subsequent trajectory nor searches for the global peak. This experiment concerns one transient focused encounter.

## What moved through the encounter?

The [R139 focused preparation](../../round139/transport/focus.md) launches two narrow first-harmonic signals from axial coordinates −30 and +30. Their transverse positions encode residues a and b. A broader second-harmonic wave gives a clock with its own phase and charge. Its half-width is 18, its axial wave number is .10 and its quadratic phase was chosen in R139 to focus near the meeting. We used the same periodic length 120, spacing and time step .025, ε = 1/8, twist one and γ = .001. The stationary reference omits both incoming signals and uses zero clock wave number and the corresponding rest chirp.

We initialize one point at the specified emission center Y = 0. Its axial coordinate is −30ck/Ω with k the launch wave number and Ω the prescribed launch frequency. No global estimate of the point's initial location is required. The formula gives only the starting coordinate. We recompute the velocity from observed fields at every subsequent microscopic step.

## A velocity from a local conservation law

Fourier transform the five counters at each transverse position and axial site i. Denote the second harmonic of the normalized displacement and canonical momentum by A and P. Use the same 2/5 Fourier normalization for each. The signed charge is ρᵢ = −Im Σ conjugate(Aᵢ) Pᵢ, summed over the 25 transverse positions. As in [R138](../../round138/worldline/report.md), rotations of this counter harmonic leave the potential invariant. The directed current along an axial link from i to j is

    Jᵢⱼ = (gₙ²/ε²) Σ aᵢⱼ Im[conjugate(Aᵢ) Aⱼ].

With K = .20890894205034952 ε², H = 1.20890894205034952 − K and b the local saturating neutral response, the coefficients for positive strides 1, 4, 5 are respectively

    K [1 − .8 γ (bᵢ + bⱼ)],    −.2 K γ (bᵢ + bⱼ),    H.

At the nearest receiver site take a Hann window w, supported within 150 sites. The aperture extends to 160 sites. A five-site margin accommodates the longest link and another five sites the neutral filter. With Δx = .025, the receiver advances by the following rule at each tick.

    Qw = Σᵢ wᵢ ρᵢ
    V = Σᵢ<ⱼ (wᵢ + wⱼ)/2 · (j − i) Δx · Jᵢⱼ / Qw
    X(next) = X + Δt V

Qw uses the incoming leapfrog momentum, initially centered at launch. During the momentum kick of duration δ the change of Qw at fixed aperture must equal δ Σ (wⱼ − wᵢ) Jᵢⱼ. We checked this directly against the post-kick momenta, with δ a half step initially. The maximum relative discrepancy was below 7 × 10⁻¹⁴. The subsequent position drift preserves charge at each site. This check tests the current calculation. It does not uniquely prescribe the spatial weighting or guarantee a positive density. The selected Qw remained positive. The active global negative fraction reached 0.0265%.

The observer's speed on active runs ranged from .1781c to .2377c at microscopic resolution. The .1 interval speeds used for timing ranged from .1789c to .2365c. The trajectory differed from the global charge centroid by as much as .6232 spatial units.

## Readout and timing

Every .1 time units, the receiver projects the clock field and interpolates its phase at X. The local arithmetic detector uses the original three window radii 1, 2 and 4 at the nearest site. In each window it extracts the first counter harmonic at axial residues zero and one, and the neutral signal at residue one. When all three amplitudes exceed the prescribed floors, their relative phase gives a candidate product. We accept a label only when all three windows agree for three consecutive samples. No scheduled meeting time enters this test.

The local detector first returned the correct product at 27.7 or 27.8. No unanimous wrong result occurred in the active histories. The 11 missing-input cases, 25 complete input pairs with γ = 0 and stationary reference gave no unanimous nonblank reading. A zero residue is an active input. Only the index −1 denotes omission.

For timing we unwrap the local clock angle and invert the measured stationary phase curve by linear interpolation. Independently sum .1 √(1 − V²/c²) using measured .1 displacements and the same limiting c as R139. The score is the largest absolute disagreement at any sample from launch to detection, divided by the final predicted duration. All clock angles advanced monotonically.

For 2 × 2 the receiver returned 4 at 27.8. Its age was 27.22829 compared with 27.21566 from the path integral. The maximum cumulative discrepancy was 0.1077%. The point was .2905 units from the clock peak. Across all 25 detections its local clock amplitude was at least 99.93% of the peak. Over the entire 34-unit run it remained at least 99.45% of the instantaneous peak and 87.29% of its own initial amplitude. The half-enclosure criterion applies at detection only.

## What information is necessary?

For the 2 × 2 trial and its stationary calibration, [a second compiled readout](offset.py) disabled all diagnostic scans outside the current aperture. Every recorded position, angle, amplitude and three-window decision matched the original exactly. The field evolution itself still spans the simulated domain.

Displacing the initial point by −1, −.5, +.5 or +1 units still returned 4. Detection moved to 28.2–29.1. Using corresponding displaced rest calibrations kept the largest error below 0.191%. Keeping the original centered rest calibration gave errors below 0.284%. This tests one input pair. We have not shown autonomous acquisition from an unknown starting position, persistence after focus, or transport without the externally designed chirp. The receiver samples the entire aperture simultaneously and performs external arithmetic on those measurements. It is not a microscopic observer built from the evolution rule.

## Reproduction

The [initial protocol](protocol.md) specified the five active a = 2 trials, the controls and the stationary reference. The [extension](extension.md) added the remaining pairs after the initial success. The [offset protocol](offset.md) addresses the need for a launch anchor. These are deterministic tests of a fixed design.

Run `sh replay.sh` with Python 3 and a C++17 compiler to rebuild the solver and recompute all records. Use `sh replay.sh --score` to recheck scoring from the saved original (`results.json`) and expanded (`extended.json`) observations. The summary (`summary.json`) contains per-case metrics. Offset results (`offset.json`) give errors ordered by centered and then matched calibration. The [flow calculation](flow.inc) and [source builder](build.py) use local copies of the R139 setup.

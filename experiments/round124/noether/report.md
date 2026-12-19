# Positive conserved charge can move in either direction under one source

**An otherwise identical change from lower to upper spatial band reversed the direction of the charge centroid.** Both launched packets had positive signed charge. Their mean accelerations over eight units of time were −2.202 × 10⁻⁹ and +2.995 × 10⁻⁹. The generated scalar field had almost the same inward gradient in the two tests. A calculation with the corresponding dispersion curvatures predicted both signs and the size of each effect.

![Predicted and measured velocity changes](velocity.svg)

## Measuring motion by a conservation law

R121's affine edge law gives each charged counter harmonic a continuous phase symmetry. Write aᵢⁿ for harmonic two, h = .2 and bᵢ for the bounded neutral field. On the W edges used below there is no counter shift. Define

ρᵢⁿ⁻½ = −Im[(aᵢⁿ⁻¹)* aᵢⁿ]/h,

jᵢⱼⁿ = cᵢⱼ [1−γ(bᵢ+bⱼ)] Im[(aᵢⁿ)* aⱼⁿ].

The density change per time step divided by h is minus the sum of outgoing currents. For other spatial axes the current includes the appropriate phase for the edge's counter shift. These edges cancel from the first W moment. With Q = Σᵢρᵢ and Wᵢ the periodic displacement relative to the probe's launch, let X = Σᵢ Wᵢρᵢ/Q. Antisymmetry gives

(Xⁿ⁺½−Xⁿ⁻½)/h = Σ₊ (Wⱼ−Wᵢ) jᵢⱼⁿ / Q = Vⁿ,

where Σ₊ counts each W edge once, including strides one and five. The coordinate difference includes the cut across the periodic box. We computed this expression and the two positions independently. The reported integer-time positions average adjacent half times, so displacement is the trapezoidal sum of velocities. No reference simulation enters these observables.

## The sign test

A prepared harmonic-1 source evolved without a drive for 320 updates. We then injected a resting Gaussian harmonic-2 packet of width 5 at W = 40. The only deliberate change between the two main probes was the spatial band and its corresponding previous-time slice. The envelope, counter harmonic, peak amplitude and source were unchanged. The charges were +0.322884 and +2.311706 in the discrete sum convention. Absolute density summed over space exceeded net charge by less than 7 × 10⁻¹³ relative for either main case. Local signed densities need not have this property for arbitrary data.

Lower-band velocity changed by −1.76145 × 10⁻⁸ and position by −6.73980 × 10⁻⁸. Upper-band velocity changed by +2.39598 × 10⁻⁸ and position by +9.12159 × 10⁻⁸. Charge-weighted mean gradients were 1.0090 and 1.0113 times the same analytic point estimate. The ratios of measured mean acceleration to c²η were +0.89929 and −1.22325, where η = −γ J₀/(4π c²d²) for d positive. Instantaneous accelerations oscillated. Their ranges, in units of 10⁻⁹, were −4.30 to +0.0155 and −4.86 to +11.65.

## Why the sign changes

Near a band edge the spatial eigenvalue is λ₀ + A p²/2 at leading order. The two carrier choices give A = +2c² or −2c². A scalar gradient perturbs the packet momentum, while the change in velocity depends on the local slope of the velocity–momentum relation. The band change reverses that slope. The discrete calculation in discrete.md retains the time-dependent carrier and the sudden launch. It predicted mean acceleration ratios +0.907 and −1.226 before the measurements. Relative discrepancies in velocity change were 0.84% and 0.20%. Relative L² errors for the entire velocity traces were 2.63% and 2.73%, and displacement errors were 2.58% and 2.75%. The original continuous lower-band estimate gave 1.66% endpoint velocity error, 0.49% displacement error and 1.96% trace error.

The comparison rejects universal free fall across these two prepared carriers in this update law. It leaves open whether a physically selected low-energy sector can exclude the upper branch. The persistent source used here is itself an upper-band packet. A theory making that exclusion must supply a viable replacement source. The finite-window charge centroid need not describe a stable localized particle.

## Validation and controls

Across all probe trajectories, the maximum relative charge drift was 3.34 × 10⁻¹⁶. The maximum discrepancy between the centroid change per unit time and current was 1.33 × 10⁻¹⁵ absolute. The periodic cut changed the velocity by at most 4.56 × 10⁻²⁹. In the absence of a probe the source produced less than 6 × 10⁻³⁰ peak global charge in harmonic two. We exclude that case from the normalized centroid calculation.

At distances ±32, ±40 and ±48 the lower-band velocity changes always pointed toward the source. After multiplication by signed distance squared the values differed by at most 1.90% from the +40 measurement. Magnitudes at opposite positions agreed to within 2 × 10⁻⁹ relative. Changing the width to 3, 7.5 and 10 gave mean acceleration ratios 0.800, 0.923 and 0.937 to the point estimate. The response depends on packet preparation even within the lower band.

For both carrier choices the source-free and zero-coupling tests gave less than 3 × 10⁻¹⁰ of the respective signals. The neutral projection retained over 99.996% of both. The charged-only lower-probe test retained 0.00297%. Changing the sign of γ or increasing N800 to N1000 altered each velocity change by less than 10⁻⁹ relative. Changing source sign and halving probe amplitude likewise changed the lower response by less than 10⁻⁹ relative. Halving the source gave a quarter of the response with relative discrepancy below 1.66 × 10⁻⁶. All frozen gates passed.

## Replay

Run `sh replay.sh` from this directory. It verifies hashes and trial labels and regenerates the two analytic predictions, trajectory summaries, comparison scores and figure from archived data. Python 3 and R119/delayed/cases.py are required. Reacquisition on the configured CUDA host uses `sh launch.sh KEY` with main, off, reverse, large, sign, halfsource and halfprobe. The run folds simultaneous x,y inversion and retains the full W range. The measurement is global, with no prescribed detector aperture.

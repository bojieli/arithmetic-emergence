# A moving wave that stays concentrated while keeping time

The earlier three-dimensional study R147 optimized a radial spectrum for a stationary clock. R209 asks whether spatial confinement and a calibrated time signal coexist for moving versions of that spectrum. The central distinction is between the preparation and the observation. **The boosted preparation explicitly assumes the Lorentz transformation.** Its agreement with continuum proper time is an identity. The quantitative questions are how much survives finite sampling, the magnetic graph, the active coupling, and a receiver that is never told the nominal speed.

## Preparations and scale

The graph is a periodic three-dimensional lattice with a five-state counter. The X,Y commutator shifts the counter by the signed rectangle area modulo five. The simulated real field retains the counter mean and the second harmonic. This is an invariant sector of the chosen R129 affine dynamics. The second harmonic feels the commutator phase even though this experiment applies no operand or multiplication gate. Its amplitude is measured with a central transverse projection. The integrated canonical charge and intensity use the full unprojected field. [R147's method](../../round147/volume/method.md) gives the graph, recurrence, canonical variables and magnetic spectrum. The charge is signed. An intensity fraction has a different physical meaning from a share of signed charge. Neither fraction here measures total energy.

The visible grid has side L, spacing and time step h=.2/d, and 5dL sites per side. The long-wave parameters are c≈1.099509 and mass parameter ≈.537315 in model units. The launch uses the R147 real radial profile on rest momenta |q|≤2π/5. For laboratory wave vector p write Ω(p)=√(m²+c²|p|²). Each occupied transverse mode retains all five magnetic bands. The exact forward lattice branch supplies the initial momentum and the common focusing phase, with laboratory focus T=34.35 for every case. Both families have normalized sum of absolute spectral amplitudes .4 before the magnetic cell expansion. They need not have the same energy. There is no correction, reset or applied drive during the observed interval.

* For boosts, q⊥=p⊥ and q_w=Γ(p_w−vΩ(p)/c²). Multiply the radial coefficient by Ω(q)/Ω(p). This constructs a Lorentz transformation in the continuum.
* For translations, shift the spectrum by a constant axial momentum 〈Ω〉v/c², where the rest mean is weighted by squared spectral magnitude. This gives first-order agreement with nominal charge velocity for small v. No Lorentz transformation is used to define this launch.

All propagations use the identical lattice law for a fixed γ. Each comparison uses its own stationary spectrum on the same grid and at the same coupling. The [original protocol](protocol.md) fixes the observers and acceptance criteria. The first observation is 29.4 and the last 39.3 at spacing .1. A spherical enclosure passes if both the moving and stationary waves keep more than half of both canonical intensity and signed charge within radius four at every one of the 100 sampled times. A selected center is rounded to the nearest axial mesh site for sphere sums.

## What the clock measures

The primary observer takes the axial first circular moment of signed charge, using the entire space. The projected complex phase measured along that line gives an age by inversion of the stationary phase. The initial phase lift uses the closest multiple of 2π to the stationary phase at 29.4. The score compares the elapsed age with the sum of Δt√(1−(Δx/(cΔt))²) along the measured path. The relative delay ratio divides the measured delay from laboratory time by the delay predicted by that path. The main tolerance is ±5% at the endpoint together with a maximum age error below 1% of the predicted terminal age and the signal and enclosure requirements. The stronger count asks how many of the 99 positive durations meet the same relative tolerance. It exposes early errors that a late reading can conceal. A fixed-origin path has no predicted delay and therefore no relative ratio.

The velocity of charge differs from the velocity of the stationarily focused scalar under a Lorentz transformation. For an infinite-volume boost the charge transport velocity is

    V = v 〈(1−u²/c²)/(1−u²v²/c⁴)〉,

with u the rest axial group velocity and weights proportional to the rest spectral charge. The broad radial spectrum gives a small-velocity slope .81510379. At v=.20 the continuum current predicts .16382. Finite free calculations at L=120 give .15818 at d=2 and .16500 at d=8. This discrepancy between charge and local clock speeds has a physical continuum explanation, in addition to the numerical errors. [The derivation](theory.md) treats the long tails from a hard cutoff and distinguishes the circular estimate from the current identity.

## Direct primary result

All 36 planned d2 records completed at L=90 and L=120 with γ=0 and .032. Each grid/coupling combination includes one stationary reference, two moving preparations and four signed velocities. The velocity .275 and the reversal −.20 were held out from the two primary speed choices. Each record runs to t=45. The 100-sample comparison uses the common focused interval only. A stationary reference can determine the minimum paired fraction. Including all paired observations, the minimum of the four required fractions is .5666787 for the charge observer.

| Nominal speed | Boost ratio L=90 | Checks | Boost ratio L=120 | Checks | Translation ratio L=90 / 120 |
|---:|---:|---:|---:|---:|---:|
| .20 | 1.02119 | 85/99 | 1.01672 | 93/99 | 1.13992 / 1.14197 |
| .35 | 1.02120 | 83/99 | 1.01791 | 93/99 | 1.13842 / 1.13906 |
| .275 | 1.02149 | 91/99 | 1.01724 | 96/99 | 1.13840 / 1.13973 |
| −.20 | 1.02119 | 85/99 | 1.01672 | 93/99 | 1.13992 / 1.14197 |

The table uses γ=.032. At either coupling the endpoint and age thresholds pass on all 16 boosts. No boost passes the stronger test for all positive durations. A relative delay ratio briefly reaches 1.238. Translation fails the endpoint test in all 16 trials and reaches the relative band on none of the individual durations, despite satisfying the absolute age tolerance. The forecast of at least one boosted charge-observer endpoint failure proved wrong. The forecast of little difference between couplings holds. Active coupling changes a charge-path terminal ratio by at most 3.75×10⁻⁶. In these launches the interaction is weak. This comparison provides little evidence about stronger coupling or a simultaneous arithmetic intervention.

The estimated trajectory matters. Projected charge gives similar ratios. Following the prescribed boost velocity instead gives terminal ratios 1.05996–1.06130 and fails the threshold every time. Following intensity gives .78848–.81069 and also fails. Even a stationary-origin sphere keeps more than half of the relevant fractions on these d2 samples. Enclosure alone is a weak test of the observer's motion.

### Verification

The direct solver propagates the spatial recurrence after spectral initialization. The independent free comparison propagates magnetic modes without forming the full grid, then reconstructs the required observables. Both methods share the launch profile, dispersion conventions and cell eigensystem, so this checks the evolution and extraction under those choices. All 18 free simulations agree within 9×10⁻¹⁴ on relative charge, normalized signal error and absolute sphere fraction error. The sphere comparison uses five times on five paths per free trajectory. The direct enclosure criterion uses every observation time. All 36 direct records passed the affine-domain guard at every tick. The maximum recorded scaled amplitude was .16015, relative total signed-charge drift at most 5.56×10⁻¹⁵, and magnitude of negative density relative to net charge below .000478. The maximum neutral amplitude was .000554. During acquisition a connection interrupted one negative-velocity launch. The repeated record reproduced the entire 257625-byte partial prefix before completion. The partial record is excluded from the scores.

The detailed audit (`audit.json`) includes ranges, signal thresholds and the specified intermediate timestamps. Full direct results (`results.json`) contain every history and free spectral results (`linear.json`) separate the free resolution comparisons. The recorded labels are deterministic parameter changes. They should not be interpreted as independent statistical replications.

## Does a finer calculation establish the clock law?

In free d8 L120 propagation, the charge observer's boost ratios are .96054–.96154 with all 99 relative checks in tolerance. Simple translation gives 1.08204–1.08534 with 15–18 checks. Local detection gives a different and more discriminating result. At the ideal boosted center of a radial wave the projected scalar U obeys ∂w U+(v/c²)∂t U=0. The [local estimator](local/protocol.md) seeks a candidate satisfying this complex relation at the first observation and then fixes a line. It infers v without a supplied velocity or global charge centroid. The relation still encodes a hypothesis about what a boosted clock looks like.

For d8 L120 the inferred boost velocities are .200115, .350257, .275349 and −.200115. All moving and stationary enclosure fractions remain above .5548 at the 100 samples. All four boosts pass the endpoint test and 99/99 relative checks with delay ratios 1.00377–1.00406. The translations fail with no relative checks in tolerance. The d8 calculation uses free spectral powers and actual unprojected site sums within the measured regions. It does not run an active d8 simulation.

The distinction between tolerance and model selection is important. Consider the free d8 L120 boost at nominal .35.

| Measured path | RMS with exact path age | RMS with quadratic speed approximation | RMS without dilation |
|---|---:|---:|---:|
| Charge | .008144 | .004485 | .196979 |
| Local | .001221 | .008996 | .299743 |

On all four d8 boost charge paths, the leading speed-squared approximation fits better than the exact path law, despite the 99/99 tolerance result. On all four local paths the ordering reverses. Neither property should be interpreted as an independent derivation of a metric. The launch assumes a Lorentz transformation, the observer matters, and the finite-box and mesh effects are measurable.

## Do local timing and concentration survive feedback?

[The direct aperture comparison](local/report.md) reproduces the global diagnostics while reading the field in a small axial window. All eight active d2 boosts at L90 and L120 retain the two measured quantities above half, yet their local delay ratios 1.05805–1.05942 miss the five percent endpoint criterion. With the same active coupling at d4 L60, local boosts .20 and .35 reach 1.01565 and 1.01619 and meet 98 and 99 of the 99 relative checks. Both translations fail. A fixed-volume free mesh study confirms a large discretization effect. The active correction is below 5×10⁻⁷ in either d4 boost ratio.

The [portable active subset](coupled/README.md) includes the stationary records, derivative and gain checks, shifted starts and a finite-speed collection model. Delaying the start can admit translated endpoints with poor histories. A pass establishes a property of one preparation, clock calibration and receiver under a specified law. Neither the arithmetic commutator nor a localized waveform alone fixes that law.

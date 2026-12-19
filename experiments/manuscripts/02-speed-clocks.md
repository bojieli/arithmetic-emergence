# A sharp propagation speed and the limits of material clocks in an arithmetic lattice

## Abstract

Can a common limiting speed give different kinds of matter a common measure of elapsed time? We study a continuous-time lattice with 125 real fields per site. A deterministic walk assigns spatial stiffnesses using an internal arithmetic group. Under specified initialization, transverse copying and amplitude restrictions, the sharp limiting speed is 0.712768190 in every direction. Other arrangements with identical single-line statistics give different directional speeds. We then ask how well prepared localized excitations keep time. A phase and amplitude detector reads irregularly spaced samples in event order against an isolated calibration. For driven returns in a uniform medium, direct spatial sampling brings the root mean square error below 0.3% of the peak predicted age shift for three profiles. An inequality on every causal interval nevertheless excludes exact agreement with the specified scalar proper time. For the mixed profile, changing the constant amplitude coefficient cannot repair the discrepancy. Independent finite-body calculations predict the mean second-half discrepancy across twelve held-out numerical experiments to 1.25 millionths of a time unit RMS. The evidence supports a conditional propagation cone, operational clocks and a measurable dependence of their readings on internal dynamics.

## 1. Three questions about time

A signal can put events in causal contact. A clock can count cycles between such events. A universal proper time requires something further. After calibration, the reading accumulated between any two events on a given path should be independent of which clock travels along it. These statements concern different measurements. In particular, averaging over a complete journey can conceal errors on the outward and return legs.

We distinguish three settings. The speed result concerns a three-dimensional lattice with a specified arrangement of bonds. A second experiment resolves the arithmetic medium only along the axis of a moving clock. A third uses a uniform spatial operator to isolate finite-body effects. Each setting supplies an evolution parameter, initial data and a spatial geometry. We investigate how much of that structure an observer must access, and which claims survive when we vary the apparatus.

## 2. A conditional sharp speed

### The microscopic law

Write H for triples modulo five with product

    (a,b,d)(a′,b′,d′) = (a+a′, b+b′, d+d′+ab′).

Each spatial site carries a real vector X indexed by g in H. Let M be one eighth of the graph Laplacian for right multiplication by the first two coordinate generators and their inverses. At spacing h let Bᵢ take the unscaled forward difference along axis i multiplied by the square root of the bond stiffness. Unit inertia and a local quartic potential give

    X_tt + h⁻² Σᵢ Bᵢ* Bᵢ X + X ⊙ M(X²)/2 = 0.

Products outside linear operators act componentwise. The spatial difference compares the same g at neighboring sites. On bond j the stiffness for g is b(pⱼg). The [specified list](../round718/mixing/report.md) permutes 25 copies of each squared speed .45², .65², .90², 1.10² and 1.45² with seed 718. The group determines which permutations the walk can implement. The numerical speed depends on the list.

For each axis an oriented walker emits its current vertex p, then moves by left multiplication. Choose the second generator if the binary digit sum of the number of prior visits to p is even, the first otherwise. Start all tallies at zero. Copy the emitted axial sequence across the transverse directions and keep it static. The walker needs unbounded visit counts. Neither this construction nor the copying rule follows from the equation of motion.

### What sharpness means

For two histories in the same medium let W be their difference. Over a fixed observation window let aₕ be one plus the maximum absolute field component in either solution. Assume haₕ tends to zero. Define the difference state Ψ by collecting W_t, BᵢW/h and aₕW, with spatial squared norm weighted by h³/125. For initial differences confined to ξ·x ≤ 0, every unit direction ξ and every δ > 0, the limiting estimate is

    ‖Ψ(t)‖_{ξ·x ≥ R} ≤ K exp{−κ[R−(c+δ)t]/h} ‖Ψ(0)‖,
    c = (mean_g 1/b(g))^(−1/2) = .712768189824.

Here K and κ are positive, independent of sufficiently small h. Sharpness means that no smaller uniform limiting speed works. There can be very small responses outside the cone at finite spacing. The distinction matters because a finite update stencil in a numerical integrator gives its own exact dependency graph.

The [walk analysis](../round962/rotor/report.md) supplies a finite reduction of an infinite sequence. After startup, a recurring state partitions the walk into four words of lengths 1000, 1500, 1500 and 2000. Each visits every offset equally often. The four words have a common suffix of 446 bonds. Thus the sum of c²/b(pⱼg)−1 has a bounded primitive χ for each label. Constant axial flux then gives the harmonic coefficient c². For smooth fields the corrected displacement contains hχ times the axial derivative. The leading microscopic gradient produces the same flux for each label. A smooth neutral pulse with broad transverse support carries positive energy at speed c in the limit, supplying the lower bound.

Smooth pulses alone leave open the possibility of a faster short-wavelength signal. For the upper bound, the [frequency test](../round942/front/report.md) compares current through each word with its kinetic and elastic energy. For the two independent longitudinal solutions at scaled frequency s, the area condition on the energy Gram matrix G is √det G(s) ≥ n/c for word length n. The common suffix permits a fixed choice of cut for each label across all four words. An [independent arithmetic enclosure](../round965/audit/report.md) checks all 500 word-label combinations. The [oblique propagation argument](../round949/oblique/report.md) uses separability of the transverse operators and exponential spatial weights. Vanishing scaled frequencies use the bounded primitive instead.

For nonlinear histories the force difference is a local matrix times W, with matrix norm of order aₕ². In time t/h the additional generator on the stated difference variables has norm of order haₕ. This permits the same limiting bound. The amplitude condition is consequential. A spatially constant vacuum of size K/h has zero energy. At K = 10 a [separate construction](../round956/nonlinear/report.md) transmits smooth signals at .963177. A bounded vacuum at infinity with bounded physical energy in three dimensions avoids this example.

### Why individual line statistics cannot guarantee isotropy

A planar comparison changes the joint law while preserving the law on every line. At each step choose uniformly between the two generators and their inverses, starting from a uniform vertex. Independent rows and columns give a common long-wave speed near .8474. Instead use a single stationary walk q and assign

    p₁(i,j) = q[i+j],     p₂(i,j) = q[i+j] r.

Right multiplication by fixed r preserves the law of the left increments. Diagonal correlations constrain the strain corrections on the two axes to coincide. For r equal to the identity the principal speeds are .71277 and .97442. For a selected shift of index 34 the neutral principal speed gap is 4.70%, and a massive branch differs from the corresponding directional neutral speed by 1.38% in the sampled directions. These [cell calculations](../round889/plane/report.md) determine the quadratic curvature of squared frequency at small wave number. An all-frequency front bound would need a separate argument. Even the long-wave result requires a joint spatial assumption.

### Local preparation from biased inputs

In an [additional preparation experiment](../round1086/mixing/report.md), two independent binary fields on an extended grid start with independent, position-dependent probabilities of one bounded between .02 and .98. Each bit updates by exclusive OR with its neighbor in the positive x direction. The two resulting bits select a signed generator. Separate spatial regions provide horizontal and vertical instructions, routed synchronously to lines initialized at identity on a common diagonal. The resulting connections remain static during measurement.

For a power of two K larger than the requested span of a row, 511K updates take the parity of 512 source bits spaced K sites apart, by the binomial identity over the field of two elements. Different requested residues have disjoint sources. The absolute sign bias of each output bit is at most .96⁵¹². Consequently 28,608 requested steps at side 64 have joint total variation distance below .000024 from independent fair steps. This bound precedes a separate mixing estimate for initial offsets. The [general argument](../round1086/mixing/report.md) extends convergence to a density-one set of preparation times in growing windows. It uses an extended supply of independent bits. On a periodic grid of power-of-two side length the same update can erase the entire input.

At side 64, the four-trial mean (`../round1086/mixing/summary.txt`) neutral speed was .847342 versus .847311 with independent fair steps. The mean maximum sampled branch discrepancy fell from 1.027% before preparation to .538%. A diagonal control sharing initial bits along each diagonal retained a 28.19% mean neutral speed gap. This is a mechanism for preparing the long-wavelength medium. It leaves open the fastest signal and any evolution of the connections while waves propagate.

## 3. Inferring order and keeping time

Two ordered position slices and local queues suffice to implement the [Verlet recurrence](../round515/causal/report.md) for the original nonlinear lattice. Its update interval and dependency edges are supplied. In an inverse experiment a local observer identified the middle of [480 shuffled triples](../round535/order/report.md) of clean, closely spaced snapshots from simultaneous neighboring fields and known force terms. Reversing the order leaves the middle event unchanged.

One way to recover duration ratios uses curvature in configuration space. Let q(u) be a linear projection of the observed fields along a regular path with increasing parameter u. Let F denote the corresponding projected physical acceleration, computed using the required spatial stencil. Project normal to the tangent with P. Then

    F = q″(u) u̇² + q′(u) ü,
    u̇² = (Pq″ · PF) / ‖Pq″‖².

This determines a positive traversal speed when normal curvature is nonzero and the projected force has the required direction. An unknown common force normalization cancels from time ratios. In [54 pulse exchanges](../round689/curvature/report.md) five irregular schedules each recovered the target phase within .01 cycle. Omitting axial neighbors reduced the count to 21 per schedule. The procedure requires synchronized local spatial data, known relative force coefficients and sufficient resolution to estimate curvature.

A second approach uses a prepared clock and an independent reference. Our weak, mixed and pure profiles, denoted W, M and P, are localized rotating fields from [finite harmonic preparations](../round494/moving/report.md). W has nominal frequency .407. M and P share frequency .39459 and differ in internal polarization. The pulse experiments launch them at rest after removing the initial neutral part, then superpose incident waves. Each has a separately evolved isolated control prepared in the same way. The observer tracks a center using a radius-36 aperture, denoted R36, and samples the 125 real deviations Q = X−1 there. For each pair of first coordinates define

    v_ab = Σ_d Q_abd exp(4πid/5)/5,     p = ‖v‖/(1+mean Q).

Unwrap the phase of the Hermitian projection of v onto its launch vector. Invert the monotone isolated phase table to obtain age A and the isolated amplitude p₀(A). With hⱼ now denoting the amplitude difference pⱼ−p₀(Aⱼ), define

    H₀ = 0,    Hⱼ = Hⱼ₋₁ + (hⱼ+hⱼ₋₁)(Aⱼ−Aⱼ₋₁)/2,
    Cⱼ = Aⱼ + αHⱼ,    α = .046.

The value .046 was chosen after [stationary pulse studies](../round1029/transfer/report.md) gave coefficients between .04175 and .04879 in this sign convention. We keep it fixed across profiles and widths unless explicitly optimizing a bound. A second phase detector sums the arguments of successive vector overlaps. Internal rotation can separate this accumulated phase from the launch projection.

The [online clock](../round1069/causal/report.md) needs only past and present exposed vectors, a launch event and the completed calibration table. On 15 archived histories, twenty random phase-trigger schedules gave worst RMS and peak differences from dense readings of 3.01 and 5.88 μtime, where one μtime is 10⁻⁶ simulation time units. Hidden random gaps of one to four frames gave 2.51 and 4.61. Alternating gaps of one and seven raised RMS to 19.87 despite correct winding. The amplitude integral is sensitive to sampling. The comparison tests reproduction of the dense clock. The reference supplies a time unit, tracking requires spatial access, and missed cycles remain possible.

## 4. Moving clocks at two arithmetic locations

The [matched-site experiment](../round1014/location/report.md) uses the deterministic walk axially and sets radial stiffness to c². The launch and leading spatial correction use the predicted speed. Each clock receives opposite signs of a neutral impulse of strength .008 in separate runs. Measure slopes over 480–680 against a matched rest run. Odd and even denote half the difference and half the sum under sign reversal. The primary odd statistic is the overlap clock rate shift. For the even statistic subtract the mean prediction 10⁶(√(1−s²)−1) in parts per million, using each measured speed s relative to rest drift in wave units.

| Profile | Fine odd speed A | Fine odd speed B | Coarse B−A odd / even ppm | Fine B−A odd / even ppm |
|---|---:|---:|---:|---:|
| W | .008058 | .008041 | unavailable | +1.683 / +.848 |
| M | .008010 | .007877 | −24.657 / −.765 | +23.334 / −2.581 |
| P | .008045 | .007836 | +28.083 / +8.974 | +8.414 / +2.815 |

P was the primary site test. Both differences had to be below 2 ppm in magnitude. Only W passes on the fine grid. The speed spread relative to .008 is .600% at A and 2.56% at B. Matching 61,109 bonds at each site preserves their word order as axial spacing halves from .04 to .02. Their physical length changes. Radial spacing remains 2. Matching the fine time step of .01 on coarse P gives +28.035/+9.062 ppm, isolating a substantial spacing effect.

M illustrates a detector dependence. Removing a backward rotating component offline while preserving launch projection reduces the fine odd overlap-minus-projection differences at A and B from −4.766 and +14.965 to +.102 and +.149 ppm. Even with launch projection and laboratory speed ratios accounting for rest drift, M retains site differences of +2.075 and +5.372 ppm. One refinement cannot determine a continuum extrapolation.

## 5. A necessary criterion on every interval

In the uniform medium use wave units x = (z−z₀)/c. The [return experiment](../round947/reunion/protocol.md) launches opposing neutral waves with free incident field

    b(t,x) = ε[F(t−x)−F(t+x)]/2,
    F(t) = S((t−240)/d) − 2S((t−450)/d) + S((t−660)/d),
    S(s) = y³(10−15y+6y²),    y = clip(.5+s,0,1).

Here d is the ramp width and ε = .008. The clock moves away and approximately returns. To leading order the ideal velocity is εF. Integration by parts turns the field gain −ε∫xF′ dt into ∫v² dt, twice the magnitude of the kinetic loss. The positive total is therefore sensitive to both couplings. Test the candidate unit-coupling proper time τ along any causal trajectory from the origin. Write u = t+x, w = t−x, U′ = exp(−εF), V′ = exp(+εF), with both primitives zero at launch. Then

    Δτ = ∫(1+b)√(1−|velocity|²) dt
       ≤ ∫√[U′(u)u̇ V′(w)ẇ] dt
       ≤ √(ΔU ΔV) ≤ (ΔU+ΔV)/2.

The first inequality uses 1+b ≤ exp(b) and drops transverse speed. Cauchy–Schwarz applies because both null coordinates are nondecreasing. Antisymmetry of F about 450 makes (U(450+x)+V(450−x))/2 independent of x. After both waves clear, the endpoint sum is also independent of displacement. Thus for gain Z = τ−t,

    Z(450) ≤ D,    Z(T)−Z(450) ≤ D,
    D = ∫₀⁴⁵⁰ [cosh(εF(t))−1] dt.

For 880 ≤ T ≤ 960 and d ≤ 200, failure to clear requires |x(T)| > T−660−d/2. Concavity gives τ(T) ≤ 1.008√(T²−x(T)²), too small for these readings. The [interval test](../round1081/limit/report.md) therefore needs no fitted trajectory. At d = 120, D = 5473.273 μtime.

[Direct resampling](../round1073/direct/report.md) evaluates the evolved fields at a smoother center from a trailing 33-frame fit. The sampling paths were precomputed from previous runs. RMS errors from onset through 960 relative to the peak predicted age shift fall sharply. The final columns bound the uniform change in readings required if a causal path must pass through these sampled positions.

| Profile | Original RMS | Trailing RMS | Second half excess μtime | Minimum change .046 | Minimum change best α |
|---|---:|---:|---:|---:|---:|
| W | 1.101% | .172% | −126.77 | 48.63 | 31.12 |
| M | 1.214% | .283% | +65.98 | 95.36 | 91.84 |
| P | 1.212% | .200% | −14.71 | 102.95 | 92.07 |

Excess averages the second inequality over late endpoints. M fails even allowing arbitrary paths. For adjustable α each endpoint excess is affine. A convex combination with weights .114849 and .885151 at 887 and 895 cancels its slope and leaves +64.085 μtime for trailing M. The coefficient audit (`../round1081/limit/arbitrary.txt`) checks clearance across the relevant coefficient range.

For positions fixed at samples, bound each intervening proper time by Lᵢ. Set rⱼ = Cⱼ−Σ_{i<j} Lᵢ. Exact readings require r nonincreasing from zero. The minimum uniform repair of these inequalities is

    max(0, maxⱼ rⱼ, ½ maxᵢ<ⱼ(rⱼ−rᵢ)).

Each rise requires moving one or both endpoints. Conversely, take the running minimum of the upper error bars clipped at zero. The last two columns use tighter segment bounds from a quadratic trial trajectory with a [variational remainder](../round1081/limit/report.md). These are numerical lower bounds in μtime for the prescribed plane. For the trailing centers, α is optimized separately per profile in the final column. The bounds allow transverse excursions and subframe changes in axial velocity. The actual self-field and a different metric factor remain outside the test.

## 6. Forecasting the discrepancy

A frozen finite-body calculation (`../round1080/forecast/freeze.sha256`) evolves first-order angular degrees 1, 3 and 5 at radial spacing 1 and time step .0625 around each isolated solution and retains the quadratic spherical response. The predicted motion is linear in ε and age gain quadratic. The independent axial simulations use spacing .04, radial spacing 2 and time step .02. The comparison uses the instantaneous R36 detector and .046 correction. Independently evaluate the weak path gain ∫(−εxF′−v²/2)dt using a smoothed displacement and velocity, predicted for the forecast and measured for the simulation. Path error is the percentage excess of mean corrected gain over mean weak path gain on 880–960.

| Profile and width | Path error forecast | Measured | Second excess forecast μtime | Measured μtime |
|---|---:|---:|---:|---:|
| W 80 | +1.284% | +1.280% | −231.1 | −230.4 |
| M 80 | +0.426% | +0.385% | +16.5 | +15.5 |
| P 80 | +0.443% | +0.387% | −61.5 | −63.1 |
| W 100 | +0.582% | +0.565% | −171.6 | −170.7 |
| M 100 | +0.081% | +0.037% | +46.9 | +45.9 |
| P 100 | +0.056% | −0.003% | −34.9 | −36.6 |
| W 140 | −0.061% | −0.087% | −98.0 | −96.9 |
| M 140 | −0.234% | −0.279% | +63.2 | +62.3 |
| P 140 | −0.310% | −0.370% | −13.8 | −15.5 |
| W 160 | −0.197% | −0.224% | −75.4 | −74.4 |
| M 160 | −0.313% | −0.358% | +63.1 | +62.2 |
| P 160 | −0.398% | −0.459% | −9.3 | −11.0 |

Across these twelve held-out comparisons (`../round1080/forecast/measured12.log`), the RMS forecast errors are .0440 percentage points for the complete trip and 1.247 μtime for the second interval. W crosses the 1% tolerance between widths 80 and 100 as predicted. All four M cases pass the whole-trip comparison and exceed the analytic second-half limit in the numerical records. For M at width 100, the coefficient required to satisfy all late bounds is at least .104895, while 1% whole-trip agreement for M requires at most .064560 (.059072 across all three). The [numerical plane control](../round1079/scan/report.md) gives a conservative error scale of 19.59 μtime at width 80, larger than M’s +15.54. The width-140 and width-160 excesses exceed 62 μtime against controls of 4.06 and 2.80. Width 120 informed development. The twelve tests share preparations and algorithms and quantify transfer within this family.

A [time-resolved check](../round1088/forecast/report.md) finds RMS errors of 2.973 μtime for individual late second intervals and 4.338 for all integer endpoints from 450 to 960. The absolute midpoint is overpredicted in every case. Absolute late mean error is 5.654 μtime RMS. Differencing removes part of this bias. The 1.247 figure also benefits from averaging over 81 endpoints and cancellation between the errors in phase and amplitude. Reusing each profile’s observed width-120 second excess instead gives 40.983 μtime RMS on the same twelve late means.

### A longer return

We then [doubled the duration](../round1082/stretch/report.md) while retaining the specified calibration and the same incident-field interpretation. For M and P the full-trip excesses changed sign. The measured excesses were 182.750 and 227.778 millionths of a time unit, respectively, against forecasts of 191.714 and 240.691. Return-half excesses reached 364.817 and 287.101. Halving the M time step from .02 to .01 changed the full and second-half excesses by only −.336 and −.127 millionths. At the longer duration, cancellation between halves no longer restored agreement even over the full trip. This test controls temporal integration error. It leaves the definition of the applied field and the choice of clock observable open.

## 7. Which part of the moving preparation matters?

A separate [comparison at matched carrier speed](../round1185/prediction/report.md) uses two internal frequencies in speed-one units. Write $m$ for the mass of the chosen harmonic, $v=1/\sqrt5$, $\gamma=\sqrt{1.25}$ and $k=m/2$. The initial field displacement is a Gaussian of transverse width 70 and axial width $d$ multiplied by a cosine of phase $\theta+kz$, where $\theta$ includes the internal label. The initial time derivative uses the same Gaussian multiplied by

$$
\gamma m\sin(\theta+kz)+(u z/d^2)\cos(\theta+kz).
$$

Here $u$ controls envelope motion. We varied $d$ and $u$ independently, holding peak amplitude fixed. This prescription contracts a rigid carrier when $d=70/\gamma$ and $u=v$. An [exact boost](../round1115/cauchy/report.md) of the evolving nonlinear solution would require its full history on a tilted slice.

A single detector samples both separately simulated waves along a common path determined by delayed observations. Rest-phase calibration is independent for each carrier. We compare each inferred duration to the polygonal proper time and the two inferred durations to one another. The [shared controller](../round1174/prediction/controller.md) uses early phase slopes and then delayed intensity measurements. A straight path at the predicted speed supplies an independent reference. All tests compare integer endpoints from 2000 through 7986 spanning at least 1000 proper time units. The grid spacing is 2/3 and the integration step .05.

| Axial width | Envelope speed | Straight low-frequency peak | Shared pair peak |
|---|---:|---:|---:|
| $70/\gamma$ | 0 | +22.93 ppm | +301.12 ppm |
| $70/\gamma$ | $v$ | +36.43 ppm | +310.05 ppm |
| 70 | 0 | −6263.67 ppm | Invalid |
| 70 | $v$ | −6265.12 ppm | Invalid |

Both shortened pairs met the 500 ppm criterion for every shared interval and for both individual readings. On straight paths the same pairs reached 986.94 and 1068.88 ppm disagreement. With the wider profiles, the high-frequency signal on the shared trajectory fell below 5% of its launch amplitude. We retain these [failed comparisons](../round1194/prediction/report.md) without assigning a valid pair score.

For the lower-frequency signal a [separate straight-path comparison](../round1196/advection/report.md) through 8000 found that the root mean square change over corresponding intervals was about 3191 ppm for the width change and 3–4 ppm for the envelope velocity change. Early motion was sensitive to the velocity term. The standard deviation of intensity-center steps over the first 480 time units increased from .0104 to .1124 when it was removed from the short packet. Both late values were near .000467.

Changing width at fixed peak also changes energy. In a [control](../round1185/prediction/budget.md), reducing the wider packet's peak by $1/\sqrt\gamma$ matched its initial invariant energy to the stationary reference within .4 ppm. The shared pair still disagreed by 9765–19665 ppm. Yet another preparation changed only the phase of the stationary packet, retaining its original rotation rate $m$. This gave 9437–19877 ppm disagreement. These comparisons show why matching motion and integrated energy alone cannot ensure the same clock reading under this calibration. They do not isolate a universal dependence on width.

## 8. Interpretation and reproduction

The speed theorem constrains transport. The interval criterion constrains readings. A finite clock can respect the first while retaining an internal response that violates the second. The strongest next test would vary body size relative to the pulse scale while independently measuring the field used for the metric. These experiments leave open whether a different calibrated observable converges to universal proper time.

Run the local replay scripts in [R962](../round962/rotor/replay.sh), [R965](../round965/audit/replay.sh), [R1069](../round1069/causal/replay.sh) and [R1014](../round1014/location/replay-local.sh). For direct sampling use [score.py](../round1073/direct/score.py) and [midpoint.py](../round1073/direct/midpoint.py). Run [R1081](../round1081/limit/replay.sh) with Bash. For the forecast table join predictions (`../round1080/forecast/predictions.log`) to measurements (`../round1079/scan/main.csv`) at time step .02 by profile and width, using l for W. The [comparison script](../round1080/forecast/compare.py) subtracts measurement from forecast. Restrict later replays to the twelve rows above.

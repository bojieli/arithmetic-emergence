# R1081 · How far are the readings from any admissible scalar clock?

The mixed receiver M violates the second-half age limit for the 120 and 200 width pulses, **even if allowed its own constant amplitude coefficient**. At width 60 the corrected M second-half mean falls below the limit. For the two steadier direct sampling paths in R1073, every receiver still needs a measurable change of reading somewhere to represent exact proper time. These tests condition on the freely propagating incident plane. No claim about the complete self-field follows.

## Common test and width dependence

Use R1067 wave units, ε=.008. Write F for steps with weights 1,−2,1 at times 240,450,660, each of width d. Set u=t+x, w=t−x, b=ε(F(w)−F(u))/2, U′=exp(−εF), V′=exp(+εF), U(0)=V(0)=0. Along **any** causal path unit age increments satisfy

    ΔA = ∫(1+b)√(1−|velocity|²) dt ≤ √(ΔU ΔV) ≤ Δ[(U+V)/2].

The first inequality uses the exponential majorant and Cauchy. For T≥880 with both waves cleared, antisymmetry at 450 gives two separate necessary limits on gain Z=A−t,

    Z(450) ≤ D,     Z(T)−Z(450) ≤ D,     D=∫₀⁴⁵⁰ [cosh(εF)−1]dt.

A path with |x(T)|>T−660−d/2 has A(T)≤1.008√[T²−(T−660−d/2)²] by concavity. This is below T−.04 even at d=200 and T=880, so all observed ages force clearance. If a candidate agrees at every integer late time, clearance persists between samples by monotonicity of u,w. Consequently Z must be nonincreasing throughout the cleared interval.

Below, μtime denotes 10⁻⁶ of a simulation time unit. The archived clock is the tracked k2 launch projection calibrated against the same isolated profile. Correction adds .046H, the R1029 scalar-normalized amplitude integral in projected age. Columns show excess over D, using the second half averaged over T=880…960. The last column uses the largest upward excursion of corrected Z on those 81 frames. W, M, P denote weak, mixed and pure. R1066, R947 and R1062 have D=6096.654, 5473.273 and 4642.098 μtime respectively.

| Profile | Width | First raw | Second raw | First corrected | Second corrected | Late rise |
|---|---:|---:|---:|---:|---:|---:|
| W | 60 | 19.30 | 289.04 | -83.26 | -313.68 | 16.53 |
| W | 120 | 15.04 | 346.19 | -72.29 | -127.88 | 9.37 |
| W | 200 | 15.59 | 292.10 | -54.88 | -46.17 | 4.87 |
| M | 60 | 127.44 | 85.92 | -131.17 | -48.59 | 39.61 |
| M | 120 | 73.94 | 88.20 | -143.81 | 58.22 | 29.81 |
| M | 200 | 66.57 | 18.90 | -108.70 | 55.36 | 18.60 |
| P | 60 | 219.54 | 66.59 | -47.02 | -117.44 | 92.76 |
| P | 120 | 155.64 | 28.84 | -67.39 | -23.20 | 63.56 |
| P | 200 | 123.08 | -38.81 | -55.21 | -7.96 | 36.65 |

All nine profile and width cases are present.

The width response is not monotonic for M. Even the narrow corrected return with a negative second excess fails the late monotonicity test. Width changes both the spectrum and the duration of the plateaus.

## Direct positioning and constant corrections

At width 120, R1073 directly samples the fields at the offline trend and the past-only trend, in addition to the original instantaneous center. The first and second corrected mean excesses become −71.12,−126.77 for offline W, −135.98,+65.98 for M and −59.16,−14.65 for P. Past-only second excesses are −126.77,+65.98,−14.71. The largest corrected M second excess is +78.90. A fitted change in velocity cannot undo those specific readings because this first test allows arbitrary paths.

For any constant c the two half excesses from projected age + cH are affine in c. Find nonnegative weights summing to one on endpoint constraints whose slopes cancel. The weighted intercept lower bounds the largest violation for every c. For width-200 M the second-half inequalities ending at 958 and 959 have excesses 62.44158+16.55980c and 62.58243−5.60081c. Weights .252737 and .747263 leave **62.547 μtime**. For R947 M at 880 and 887 the corresponding minimax excess is 51.419. Direct smooth and past-only M give 64.076 and 64.085 on 887 and 895. The all-endpoint fit here starts at 880, explaining the change from R1067’s 830-start witness. Width-60 M allows the two half inequalities to be satisfied.

This elimination also checks the clearance assumption for unrestricted c. If a proposed age differs everywhere by at most 500 μtime, first-half and prefix bounds limit c below and above respectively, using a positive H before reversal and negative H at reversal. Testing the worst endpoint age across that interval still forces clearance. Larger perturbations already exceed the lower bounds here. The coefficients and margins are in arbitrary.txt. An excess of E requires at least E/2 change somewhere since either endpoint could move. For any other time-local or history-based readout, these constraints apply directly to its output when the unit scalar interpretation is claimed. They cannot exclude all possible readouts.

## Sharper necessary test conditional on spatial samples

Now require the path to pass through measured axial positions xᵢ at the integer samples. Transverse excursions are unrestricted and no interpolated velocity is assumed. For each interval choose an upper bound Cᵢ on its causal age. The sum of √(ΔU ΔV) bounds already accounts for lost age due to axial motion. The full-record discrepancy

    dⱼ = measured age at j − ∑ᵢ<ⱼ Cᵢ

must be nonincreasing from zero for an exact clock. This tests every contiguous interval. The minimum uniform change to obey the relaxed constraint with the launch fixed is exactly

    max(0, maxⱼ dⱼ, ½ maxᵢ<ⱼ(dⱼ−dᵢ)).

Necessity follows by moving each endpoint by at most the allowed error. Sufficiency for these inequalities follows by taking the running minimum of the upper error bars clipped at zero. The minimum RMS change follows by nonincreasing isotonic regression clipped at zero. These give lower bounds for any replacement readout, independent of chosen features. We also optimize c separately per record and per norm. The sup search uses linear inequalities with an independent dual witness, and the RMS objective is distance to a convex set along a line.

To tighten Cᵢ, maximize the axial proper-time functional between the two observed endpoints using an explicit trial curve with a rigorous residual allowance. In local time s∈[0,1] take X=xᵢ+vs+a s(s−1)/2, with v=xᵢ₊₁−xᵢ. Choose a by the point equation at s=.5. Denote γ=(1−X′²)⁻½. The first variation against zero-endpoint displacement η is ∫Rη, with

    R=γ(bₓ+X′ bₜ)+(1+b)γ³a.

Write H₁=ε·3.75/d ≥ max(|bₓ|,|bₜ|), J=ε·2·5.774/d² bounding each second derivative, V=max|X′|, G=maxγ. Expanding the field factor in position, and using curvature ≤−1 for √(1−speed²) around the trial speed, bounds the functional increment above by

    ∫Rη − λ∫η′²/2,   λ=1−ε−J/π²−2 H₁VG/π.

Indeed the field remainder contributes at most J∫η²/2 and the cross term at most H₁VG∫|ηη′|. Apply the zero-endpoint Poincaré inequality. This bound needs only that the competitor is causal. It does not impose the trial speed bound on the competitor. If |R|≤r the largest possible increase is r²/(24λ) by comparison with the quadratic maximizer r s(1−s)/(2λ). We bound r by |R(.5)|+max|R′|/2 using

    |R′| ≤ G[J(1+V)²+H₁|a|]+G³H₁|a|(1+V)²+3(1+ε)VG⁵a².

The program checks λ>.99, V<.06, and |R(.5)|<10⁻¹⁵. Total allowed trial error for direct runs is below .000423 μtime. Splitting integrals at every step crossing, 12- and 20-node quadratures agree to below .000001 μtime summed over all steps. For an independent truncation check, on each piece the field along the quadratic trial has degree at most ten. Expanding √(1−speed²) through the sixth power in speed² gives total polynomial degree at most 22, integrated exactly by 12-point Gauss–Legendre in real arithmetic. For speed ≤.06, twice the summed absolute tail bound is at most 2·960·1.008·.06¹⁴/(1−.06²), below .00002 μtime. Floating-point operations including step-crossing locations are not interval certified.

| Direct R1073 | Sup change .046 | Sup change best c | RMS change .046 | RMS change best c |
|---|---:|---:|---:|---:|
| W smooth | 51.91 | 31.59 | 26.43 | 8.67 |
| W past | 48.63 | 31.12 | 24.54 | 8.53 |
| M smooth | 94.77 | 91.20 | 33.73 | 32.41 |
| M past | 95.36 | 91.84 | 33.98 | 32.62 |
| P smooth | 88.33 | 87.42 | 29.51 | 29.25 |
| P past | 102.95 | 92.07 | 33.57 | 30.92 |

All 961 readings enter. The scale is small relative to the full age and permits close approximate clocks. Accurate motion between samples cannot remove the lower bounds. The optimized coefficients minimize the necessary change, with no guarantee that corrected clocks would be exact.

### How close is the bound to the attainable error?

The fixed .046 columns can be approached within .00043 μtime at these samples under the unrestricted causal-path assumptions. Replace each upper bound by the actual age of the trial segment, recompute the optimal reading by isotonic regression or the running minima, and call the resulting desired increment a fraction f of the trial age. The script attain.py verifies 0<f≤1 in every unit interval. In the prescribed plane keep the trial axial path and add transverse velocity of magnitude √(1−f²)√(1−X′²). Flip its sign where the integrated transverse displacement reaches half of the unsigned interval total, returning to the axis at the next sample. This produces precisely the fraction f of the trial age. No field recalculation is needed because b is transversely invariant. Such paths can have sharp turns. This construction demonstrates sharpness for a permissive kinematic class, without proposing a dynamical origin or a realizable local estimator for the modified readings.

## Robustness and limitations

The original center is a detector with substantial periodic motion. Treating every instantaneous location as a physical worldline would require order 10⁵ μtime changes. Its peak intersample axial displacement is about .05, versus .008–.0093 on direct smooth/past paths. No such identification is needed for the midpoint table. As a sensitivity test allow independent errors ρ=.0025 wave units in each offline smooth position, encompassing the observed offline versus past differences. Keep the readout fixed. The inequality √(ΔU ΔV)≤(aΔU+ΔV/a)/2 with a=√(ΔV/ΔU) at the recorded endpoints gives a separable upper bound on each segment. Sum before bounding position errors so adjacent derivatives cancel. For each interior coefficient pair (p,q) multiplying (U,V)/2 add

    ρ |pU′−qV′|/2 + ρ² ε exp(ε) (3.75/d)(|p|+|q|)/4,

and apply the same endpoint formula, with zero error at launch. The resulting .046 sup-change lower bounds remain 22.25,81.42,64.64 μtime for W,M,P. This assumes only an uncertain path for the same phase data. Actual spatial resampling changes the phase. Decimating to a cadence of 16 and using only the simpler null inequality leaves necessary .046 RMS changes 20.61,33.02,28.32 on that reduced set.

A separate free-plane replay uses h=.04, dt=.02, double precision. The time integral of grid-point maximum error from 450 through 960 over |physical displacement|≤100 is 43.90,6.21,1.59 μtime for widths 60,120,200. Bilinear interpolation of the analytic plane adds at most 5.81,1.46,.53 by the same J derivative estimate. The recorded near-unit ages impose a total-travel bound enclosing candidate paths in this tube by concavity. Over the cleared interval 880–960, the numerical maximum integrated field within |x|≤.13t+.2 is below .0003 μtime for all widths. These checks support the free-plane interpretation as a numerical benchmark only. They do not test wall effects, the response of a finite body, the self-field or whether the measured local scalar is the free field. A different rate factor along the path could cover a positive interval deficit only if its integrated positive change is at least the deficit, with speed fixed or covered by the same upper bound.

Run bash replay.sh in round1081/limit. The width data use compare.txt and arbitrary.txt. Run refresh.py after additional records arrive to regenerate the width table. Tight bounds are in tight.txt, isotonic.txt at stride one, and the sampled-path section of arbitrary.txt. The looser analytic controls use sharp.txt, path.txt and the longer strides in isotonic.txt. Plane tests are in plane.txt. CPU only.

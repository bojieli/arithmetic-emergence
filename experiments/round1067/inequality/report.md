# R1067 · A path-independent test inside the excursion

**The mixed clock M rules out every constant correction of the form projected age + cH as exact point proper time in the imposed free plane.** Here H is the R1029 integral of the change in scalar-normalized k2 norm, evaluated in projected age. Three samples at 274, 450 and 880 suffice at either amplitude. The result survives the offline R1072 center-jitter estimate. The contradiction concerns a specified clock readout and metric factor. Changing the actual trajectory alone cannot fix these readings. Measuring phase at a different point changes the readings themselves and remains a possible remedy.

## Bound for an arbitrary stop

Use speed-one coordinates relative to the launch center. Write the plane as b=ε[F(t−x)−F(t+x)]/2. For R945 and R970, F is a single clamped quintic step centered at 300 of width 150. For R947 take three steps at 240,450,660 of width 120 with weights 1,−2,1. Each step is y³(10−15y+6y²) with y=clip(.5+(t−center)/width,0,1). Define

    U(s)=∫₀ˢ exp(−εF) ds,    V(s)=∫₀ˢ exp(+εF) ds,
    u=t+x,   w=t−x,         L(t,x)=[U(u)+V(w)]/2.

For any causal path from the origin and any subinterval, unit conformal proper time A obeys

    ΔA=∫(1+b)√(1−|velocity|²) dt
        ≤∫√(U′(u)u′ V′(w)w′) dt
        ≤√(ΔU ΔV) ≤ ΔL.

This uses 1+b≤exp(b), drops transverse speed, and applies Cauchy and the arithmetic mean. Neither force law nor measured center enters. At time T the best prefix inequality of this form is A(T)≤max over |x|≤T of √[U(T+x)V(T−x)]. This optimizes the upper bound, which need not be attained by the actual conformal action.

For the profiles tested the logarithm of this product is strictly concave. Indeed a=U′/U has derivative −a(a+εF′), with a≥exp(−2ε)/(2T) and the analogous sign-reversed result for V. This lower bound exceeds ε max|F′| through each run, including .008. Hence the unique maximizer solves U′V=UV′. Bisection uses 42 iterations. Piecewise integration of exp(±εF)−1 by degree-40 Chebyshev interpolation agrees with separate quadrature within 2.3×10⁻¹³ on the test points. Times and positions vary freely between prefixes.

### Prefix findings

All exposures use tracked R36 launch projection on the 125 fields with R860/R863 matched isolation and R1027 dense phase inversion, as in R1065. We use 1 μtime (10⁻⁶ simulation time) as a reporting threshold. R945 (.008,.004) and the longer R970 (.008) have no projection or +.046H prefix above that threshold. R947 (.008,.004) also has no such corrected prefix. For raw R947 projection the following violations occur at both amplitudes.

| Receiver | First run above threshold | Second run | High peak excess near 450 | High peak excess late |
|---|---|---|---:|---:|
| W | 449–450 | 693–960 | 21.34 | 411.33 |
| M | 448–452 | 696–960 | 73.94 | 210.13 |
| P | 447–453 | 692–960 | 155.64 | 252.78 |

All numeric excesses hereafter use μtime. An endpoint can optimize one prefix without being compatible with another. This matters especially for the corrected readings.

## The midpoint splits the bound exactly

For R947, F(450+x)=−F(450−x) at all x. Therefore ∂ₓL(450,x)=0 globally. At a late time T with both T±x≥720, L(T,x) is again independent of x. Consequently **each half individually** satisfies

    A(450)−450 ≤ D,
    A(T)−A(450)−(T−450) ≤ D,
    D=∫₀⁴⁵⁰ [cosh(εF)−1]dt.

D is 5473.272976 at .008 and 1368.313327 at .004 in μtime. It is exactly half the R1058 total ceiling. A deficit in one half cannot compensate for an excess in the other. For the recorded ages clearance is forced at T≥830 by A(T)≥T−.04 and the independent concavity bound A(T)≤(1+ε)√(T²−x²). At T=830 the maximum |x| is 104.68 at high strength, below T−720=110. The gap widens thereafter.

| R947 .008 | First-half excess | Mean second excess T=880–960 | Largest second excess T=830–960 |
|---|---:|---:|---:|
| W projection | 15.04 | 346.19 | 396.28 |
| M projection | 73.94 | 88.20 | 136.19 |
| P projection | 155.64 | 28.84 | 97.15 |
| W +.046H | −72.29 | −127.88 | −122.59 |
| M +.046H | −143.81 | **58.22** | **71.14** |
| P +.046H | −67.39 | −23.20 | **28.03** |

At .004 the corrected M second mean excess is +14.68. The exact second mean bound alone on M requires c≥.135355 high and ≥.136070 low. R1065 obtained [.04085,.05098] by allowing 1% errors on other quantities. These intervals do not intersect if the split inequality must hold exactly. M’s +58.22 is 1.06% of its half budget and .53% of the total budget.

### One clock, three times, no possible constant coefficient

For M at high strength the following inequalities are necessary. The gain excess over the optimized bound at 274 is −7490.18+101.601c. Thus c≤73.73. The first half requires 73.936−4733.693c≤0, so c>0. For all 0≤c≤100 the observed age at 880 exceeds the maximum for an endpoint outside the cleared region. But the excess from 450 to 880 is **47.579+47.763c**, strictly positive. At .004 the analogous second excess is **12.072+11.239c** and the same sign contradiction holds.

A stronger pair of late witnesses at 864 and 903 has opposite slopes in c. Weighting 903 by .450263 and 864 by the remainder cancels c and leaves a +53.992 violation at high strength. The low case gives +13.626. Thus at least one of those two second intervals must miss by that amount or more for every candidate coefficient in the allowed range. This is an exact conditional exclusion using numerical archived readouts. The times were chosen retrospectively. It does not exclude approximations at a looser error tolerance, variable coefficients or other clocks.

## Interior increments and the tracker

For each prefix with age A solve U(t+x)V(t−x)≥(A−10⁻⁶)² for its outer endpoint interval. The small relaxation avoids numerical false exclusions near onset. For any two such times t,t+h, monotonicity of both null coordinates bounds their intervening values by a rectangle. Maximize F(w) and minimize F(u) separately there, evaluating endpoints and knots. This gives the necessary incremental bound ΔA≤h[1+ε(max F(w)−min F(u))/2]. It is deliberately conservative.

At .008 the largest impossible corrected one-step increments on the R945 ramp are 294.91,297.50,300.25 for W,M,P. R970 repeats them. Across the three R947 ramps the largest on each ramp for each receiver range from 275.34 to 356.42. These large effects do not survive the same seven-time-unit test. After effective clearance, A−t must be nonincreasing. R945/970 have marked short oscillations but no upward excursion after averaging 15 samples. R970 excludes the last eight from incremental post-clearance checks because the phase inverse uses a 16-point stencil.

R1072 predicts a steadier center reading by adding v(rawx−x), with x from width-65 position demodulation and v from a width-45 quartic derivative, all in wave units. This prediction uses motion data to change the clock. The bound itself still maximizes over every possible trajectory. With this term the R945/970 corrected one-step ramp and late rises disappear, and R947’s maximum one-step ramp violations shrink to 12.80,3.25,11.08. No primary jitter-adjusted prefix exceeds the ceiling by 1 μtime.

**The midpoint contradiction survives.** Corrected M’s second mean excess becomes 58.036 high and 14.632 low. Widths 21 and 65 shift the high result by less than .004. The two-time weighted witness is still +53.804 high and +13.579 low. R947’s maximal upward excursions over 830–960 are 9.37,38.85,63.51 with jitter correction and 9.37,38.86,63.56 without. Width-31 moving averages still rise by 2.78,27.00,26.66 respectively, with either method. This is a diagnostic prediction, pending direct smooth-center measurements.

## Numerical scope and replay

A plane-only h=.04 dt=.02 leapfrog replay through the R947 box gives maximum error 2.74×10⁻⁸ for |physical displacement|≤100. At t≥450 its time integral of spatial suprema is 6.211 μtime, and bilinear interpolation of the analytic plane costs ≤1.46 more through T=960 (use |S″|≤10/√3). The same tube contains all paths consistent with the near-unit recorded ages at every integer time by concavity applied to total axial travel. This free-plane scale is well below the M discrepancy. The field and errors halve at .004. After clearance the numerical field integrated maximum in |x|≤.13t+.2 is under .003 μtime. This replay is a floating-point check with no radial wall, self-response or scattering. The analytic bounds apply to the prescribed continuum plane. The saved receiver itself is extended and carries internal phase dynamics.

Run bash replay.sh in this directory. The main files are results.txt, increments.txt, midpoint.txt, tracker.txt and witness.txt. The files verify.txt and plane.txt contain the numerical controls. The scripts also recognize the related width-200 and width-60 cases when present. Exploratory future.py samples intermediate endpoints on a finite grid and plays no role in the exclusions. No new production simulations were requested.

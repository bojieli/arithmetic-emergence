# Quadratic response of a driven clock

This extension of the R511 axial tide calculation treats the driven motion and the clock itself as coupled field perturbations. The only inputs are the prepared initial data, specified external drive, spatial taper and boundary model. There is no timing parameter fit to moving data.

## Derivation

Take ε to scale the target speed. The calibration is λ=ελ₁+O(ε³) and the programmed scalar zero is εZ. The free field obeys Ẍ−∇²X+F(X)=0, where F(X)=X L(X²), all products are pointwise, and L is the internal four-neighbor operator divided by 16. Write δX for X minus its counter average. The drive adds ελ₁ f(t) χ(r) (rμ−εZ)δX to the acceleration, with μ the cosine from the axis. Expand

    X = A + ε μ B + ε² [C + P₂(μ) D] + O(ε³).

Here A is the exact evolving unforced radial state. All higher coefficients have zero initial displacement and momentum. Let H=L(A²−1), J=L(2AB), K=L(2AC+B²/3), and Δℓ=∂ᵣ²+2∂ᵣ/r−ℓ(ℓ+1)/r². Then

    Ä − Δ₀ A = −AH
    B̈ − Δ₁ B = −BH − AJ + λ₁ f χ r δA
    C̈ − Δ₀ C = −CH − BJ/3 − AK + λ₁ f χ (r δB/3 − Z δA).

The angular coefficient 1/3 comes from the average of μ². No ℓ=2 term contributes to the central scalar value through second order, by regularity. The ℓ=2 mode also cannot affect the first moment of the energy at first order. Thus the above three sets of radial equations suffice. In the code the orders absorb their factors of ε. A fourth-order radial stencil evolves r(A−1), rB and rC. At the origin these extend as odd, even and odd functions respectively. Enforcing the wrong parity at the origin would change the dipole equation.

The physical energy density without external work has zeroth and first coefficients

    e₀ = ⟨(Ȧ²+Aᵣ²)/2 + (A²−1)H/4⟩
    e₁ = ⟨Ȧ Ḃ + Aᵣ Bᵣ + AH B⟩.

The derivative of (A²−1)H/4 gives AH by symmetry of L. The measured energy centroid through a fixed sphere is εx plus odd higher orders, with x=∫r³ e₁ dr /(3∫r²e₀ dr). This predicts the path without using a moving history. For the k=2 readout W, the fixed-origin phase change is ε² Im(W_C/W_A). Along the energy path the numerator becomes W_C + x W_{Bᵣ} + x² W_{Aᵣᵣ}/2. The predicted kinematic lag is ε² φ̇_A(t) ∫ ẋ² dt /2. The intrinsic response subtracts nothing by hand during acceleration. The signed residual is the phase change plus kinematic lag, divided by the lag. A positive result means less lag than expected. At nonzero velocities the calculation omits all effects of fourth and higher orders in the clock reading and third and higher orders in position. Accumulating errors or a large displacement compared with the core invalidate a uniform small-parameter argument.

## Retrospective checks and predictions

The S300 and S450 cases were already known. On A the calculation predicts a reversal of the endpoint residual as spacing increases. B remains positive. The following numbers compare the spherical forecast and direct axial calculation using E150. They are fractions of final kinematic lag expressed in percent.

| Journey | Predicted A | Direct A | Predicted B | Direct B |
|---|---:|---:|---:|---:|
| S300 open | +8.03 | +7.79 | +10.99 | +10.68 |
| S450 open | −22.69 | −21.81 | +5.96 | +6.28 |
| S700 dipole, ordinary L500 | +17.51 | +18.38 | +6.25 | +7.24 |
| S700 broad, ordinary L500 | +17.80 | +18.94 | +7.81 | +8.58 |
| S700 short, ordinary L500 | +6.01 | +6.45 | −.64 | +.24 |
| S2100 six-mode, ordinary L500 | +17.60 | +15.38 | +13.80 | +12.75 |
| S2100 broad, ordinary L500 | +19.46 | +17.60 | +12.51 | +11.62 |
| S2100 six-mode, matched L500 | +8.09 | +7.26 | +7.51 | +7.38 |
| S2100 broad, matched L500 | +11.40 | +10.65 | +6.84 | +6.71 |

S2100 forecasts were evaluated before reading the corresponding driven axial data. The simulated waveform and shell choices had already been made at that point. S620 below is a separate test with predictions computed before launching the moving jobs. The Legendre expansion is only second order. On the longest ordinary L500 drives it overestimates endpoint displacements. Its response is most useful when the clock returns and the dipole remains small.

## Prospective drive tests

Before launching either axial test, I registered S620, D240 at nominal speeds .012 and .024 with uncorrected shell beyond 800 through T=1600. At .012 the predicted lags .0262731 and .0333649 compare with .0262745 and .0331917 in the direct evolution. These differences are .0044% and .543% of kinematic lag. The RMS distance of the predicted path from the observed one is .000140 and .000173 of initial axial RMS. The predicted relative timing errors +14.95% and −4.48% compare with +15.04% and −4.01%. This predicts the failure of A's clock criterion in a test where the position return succeeds. A's numerical prediction rises from +14.95% to +15.27% at h=.5, dt=.025. B's changes to −4.58%.

I separately evaluated the paired quadratic response on 154 (S,D) choices. The eligibility test used a predicted lag above .02 radians and final shift below .003 axial RMS for each clock. Rank the candidates by the largest absolute endpoint or last-60 mean relative residual across the pair, plus .35 times the larger peak moving-center phase residual normalized to final lag. The forecast map (`landscape.svg`) distinguishes the endpoint residual from that combined score. The winning design uses S=700 D=100, nominal speeds .016 and .024, T=1620 and L=1040. It has been fixed for the direct axial evaluation. Quadratic theory rescales the path and lag but leaves the fractional forecasts unchanged.

| Quadratic prediction | A | B |
|---|---:|---:|
| Endpoint lag error | +1.48% | −.04% |
| Last-60 mean | −1.32% | +1.90% |
| Maximum moving-track error / final lag | 4.45% | 7.27% |
| Lag at .016, radians | .066422 | .069686 |

At h=.5 and dt=.025 these endpoint predictions change to +1.63% and +.07%. The near-zero sign on B is unresolved. Moving the shell from 840 to 1520 changes the predictions by less than .00001 percentage point. The initial data and observables are held fixed as the drive changes. Selection is internal to a finite set of phase-response forecasts. There is no search of the new direct trajectories.

## Direct check of the selected design

At v=.016 the chosen pulse returned both field configurations and met the timing criteria. The observed fixed-origin lags were .066341 and .069069 radians. Integrating the measured E150 paths gives .067350 and .069519. The resulting endpoint errors are +1.50% and +.65%, and the final 60-unit means are −1.20% and +2.55%. The maximum moving-center discrepancies through t=1620 are 4.14% and 6.55% of final kinematic lag. The full quadratic predictions miss the measured lags by .12% and .89% of the kinematic lag. Residual errors can change sign. The criterion concerns the cumulative time shift, not precision at every instant.

At maximum displacement A and B move .960 and .625 times their initial axial RMS extents, returning within .00038 and .00150 RMS. The measured peak speeds are .016160 and .016077. Central amplitudes stay above .99 of the initial amplitude over the last 60 units. Replacing the energy center with I or E100 and varying the velocity derivative span from 21 to 81 samples gives worst absolute endpoint error 1.82% and worst moving-center excursion 6.75% across the two clocks. Full observed and predicted errors appear in the prospective comparison (`prospective.svg`).

The independently requested larger-speed test of the off-design S620 D240 drive returned both states with errors +14.92% and −2.59% at .024, compared with +14.95% and −4.48% predicted. The largest error of the quadratic lag forecast was 2.22% of kinematic lag. The path RMS errors were .00084 and .00134 initial RMS. This distinguishes predictive success of the response calculation from the separate 10% requirement on the clock.

Of the 154 speed-normalized forecasts, 58 had both endpoint and final-60 mean errors and worst excursions below 10% for both profiles. Nineteen cleared 7.5%, none cleared 5%. A and B endpoint errors over this particular grid have correlation −.475. These are descriptive grid statistics, neither a population probability nor a lower bound on achievable error.

The selected waveform also passed at .024. The lag errors are +1.73% and +1.58% at the endpoint, −1.01% and +3.41% over the final 60, and at most 3.75% and 6.46% on moving tracks over the entire journey. A and B separate from the origin by 1.44 and .94 initial RMS and return to within .00128 and .00459 RMS. Residual speed is below .00017 in both. The predicted lag errors differ from the direct ones by .26 and 1.62 percentage points. Direct phase lag divided by nominal speed squared varies from 259.15 to 258.70 for A and from 269.80 to 266.64 for B between .016 and .024.

### Resolving the quadratic sources

At fixed A and B in the expansion, C satisfies a linear equation with three independent sources. Recompute C with only the scalar offset −λ₁fχZδA, then only the gradient feedback λ₁fχrδB/3, and subtract these results from full C to obtain free-force coupling. The terms in the following table are their separate **lag** contributions in radians. Their signs refer to the programmed-zero drive.

| Clock and test | Programmed offset | Drive acting on dipole | Free force | Total |
|---|---:|---:|---:|---:|
| A, S300 .02 | +.07367 | −.18262 | +.14704 | .03809 |
| A, S450 .02 | +.11653 | −.36988 | +.33274 | .07939 |
| A, S700 .016 | +.14642 | −.36537 | +.28536 | .06642 |
| B, S300 .02 | +.08209 | −.19718 | +.15318 | .03810 |
| B, S450 .02 | +.14058 | −.30775 | +.23035 | .06318 |
| B, S700 .016 | +.15036 | −.28556 | +.20488 | .06969 |

The R508 open-minus-lab lag differences were .06974 and .08254 at S300. A's .07367 quadratic offset approximation is less accurate than the independent nonlinear stationary test .06921 because the scalar offset itself perturbs the internal state. The large opposing terms in C show why only reducing the spectral weight at one or two periods can fail. Their decomposition refers to the chosen origin and drive and includes rigid translations. Individual entries are not independent clock processes.

### Third preparation

No C data entered the drive selection. Before any C axial motion, I predicted S700 D100 on the R488 isolated C profile .38798, using its own E/A=.336078 and the same trajectory prescription. At .016 the predicted lag .076065 exceeds the E150 kinematic prediction .065620. The endpoint error is −15.92% and the last-60 mean is −13.74%. Halving h and dt in the quadratic model gives −16.47% and −14.21%. This predicts a failure of timing transfer even if the same experiment returns C to the origin.

The .024 C trajectory returned to within .00113 axial RMS, after reaching 1.654 RMS, but its lag .168980 exceeded the path prediction .147484. Timing residuals are −14.57% endpoint, −12.85% mean, with a 15.11% moving peak. The quadratic absolute lag forecast .171146 misses the observed lag by 1.47% of the kinematic shift. Comparing the entire moving-phase residual with its parameter-free quadratic forecast gives 1−SSE/SST=.9961 and RMS discrepancy .295% of the expected final kinematic lag. This metric scores the phase residual after the path contribution has already been removed from each series and uses no fitted trend.

### Extending the grid to three preparations

Adding C to the same 154 quadratic forecasts leaves 40 predicted joint passes at 10%, three at 7.5%, and none at 5% for endpoint, final-60 mean and peak moving discrepancy. The previous two-state winner fails when applied to the third. Ranking the larger set under the same objective now selects S525 D180, predicting endpoint residuals −3.07%/+.48%/+3.54% and peak moving discrepancies 7.09%/8.84%/8.30% for A/B/C. Ranking by maximum path discrepancy alone selects S475 D260 with predicted 6.71%/6.64%/6.45%. These are quadratic forecasts. A finite search cannot establish a fundamental accuracy limit.

### Time step and speed checks

The smaller speed .016 returned C to within .00053 RMS. The measured lag .075702 exceeds the kinematic prediction .065659, giving endpoint −15.30%, last-60 mean −13.47% and peak 15.64%. The quadratic forecast misses the measured lag by .55% of the path lag. Its predicted moving-phase residual has RMS error .118% of that lag over the whole history. The clock accuracy achieved with A and B has not transferred to C. The field calculation predicting the clock error has transferred.

At .016, repeating A and B with dt=.025 gives endpoint errors +1.690% and +.741%, with maximum discrepancies 4.07% and 6.53%. Both still meet the criteria. The half-timestep check uses h=1. Only the radial quadratic calculation was refined spatially to h=.5.

### Unused-state prediction

The selected S525 D180 waveform gives the following predictions at .016. D=.3894 from R488 was withheld from any choice of pulse. The individual impulse strengths again use only the rest momentum response.

| Profile | Forecast lag | Endpoint residual | Mean residual | Peak moving residual |
|---|---:|---:|---:|---:|
| A | .048520 | −3.07% | −.81% | 7.08% |
| B | .048615 | +.48% | −2.43% | 8.84% |
| C | .044624 | +3.54% | +3.90% | 8.30% |
| D | .046758 | −.60% | −1.52% | 5.43% |

All direct trajectories in this comparison begin without motion, are driven with S525 D180 and observed through T=1350 including 120 units of free motion. The same L=905 ordinary shell beginning at 705, h=1, dt=.05 and measurement conventions apply throughout. The D forecast changes to −.63% endpoint on the finer h=.5 dt=.025 radial grid. The largest shift among the four endpoint forecasts on refinement is .50 percentage point on A.

### S525 D180 direct axial result

All four clocks passed at nominal speed .016. In the following direct results, lag is measured at the fixed origin. The endpoint and mean residuals compare it to the path prediction from the energy centroid inside radius 150. The peak compares the phase measured at the moving center to the corresponding path prediction through the entire trip, normalized by the final path lag.

| Profile | Path lag | Observed lag | Endpoint | Mean | Peak | RMS phase forecast error / path lag |
|---|---:|---:|---:|---:|---:|---:|
| A | .046948 | .048597 | −3.51% | −1.03% | 6.94% | .147% |
| B | .048860 | .048398 | +.94% | −1.84% | 8.40% | .279% |
| C | .046044 | .044447 | +3.47% | +4.10% | 8.24% | .081% |
| D | .046517 | .046605 | −.19% | −1.48% | 5.34% | .056% |

The complete phase histories (`four.svg`) compare moving-center residuals with the predictions from the spherical field equations. D passes without participating in pulse selection. The predicted D lag .046758 differs from the measured value by .33% of the path lag. Its time-dependent phase residual has 1−SSE/SST=.9990 under the prediction with no fitted trend. The actual endpoint residual for D is sufficiently small to change sign with path detector. Its exact sign is not resolved as a physical observable.

A, B, C and D peak separations are .698, .455, .802 and .780 axial RMS. Over the last 60 the maximum displacement is .00155 RMS across the four E150 tracks, and the maximum residual speed is .000036. The measured peak speeds span .016058–.016075. The RMS error of the radial centroid prediction stays below .000824 initial RMS. Using the alternate E100 and I paths also gives a joint pass, with peak phase residuals under 8.93% and residual speeds below .00025. These results cover a finite time, externally prescribed impulses, and four prepared states from one internal family. In particular D's delayed instability in R478 is outside the test horizon.

The main advance is the ability to forecast a physical clock's deviations and select a common drive prospectively, including a measured transfer failure and an independent fourth-state success. The wave equation already prescribes a limiting speed. Neither the field equations nor the arithmetic alone have been shown to generate the clock protocol, a unique time standard or an observer-independent accuracy bound.

### Speed dependence

The [four-profile speed test](speed/report.md) extends this result using the same drive. In the low-speed extrapolation the worst moving-phase discrepancies over each trip approach 5.33–8.84% of the kinematic lag. This is consistent with the radial prediction of an order-v² response of the internal clock that survives division by an order-v² lag.

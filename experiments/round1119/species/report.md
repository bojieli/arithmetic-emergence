# R1119 | A scalar pulse and two rotating clocks

**The two clocks advance by nearly the same total amount but have measurably different rates during and after the pulse.** The differential rate reaches 14–15 ppm on a long interval for the same Gaussian width. Matching the dimensionless width leaves about 6.3 ppm. A different two-Gaussian profile increases the difference to 30–31 ppm. These exceed the prespecified 2 ppm comparison, while both clocks remain localized.

## Independent implementation

The [R1118 pulse](../../round1118/pulse/protocol.md) is an initially prepared free displacement added on all five labels, with its corresponding velocity. For f(t)=a exp(−(t−3500)²/(2σ²)) the field in vacuum is its average over [t−r,t+r]. We use a=±.001 and σ=600 unless specified. The clocks evolve with the full five-cycle graph K=(2I−Y−Y⁻¹)/8, quartic force −X K(X²)/2 and unit wave speed. This is the exactly x-independent sector of [R1101](../../round1101/memory/report.md). These two species are prepared carrier choices in the same theory.

The [CPU solver](field.cpp) evolves r(X−1) with an odd extension at the origin, a fourth-order second derivative and leapfrog time stepping. R1118 instead evolves the physical field directly with a lower-order radial stencil. The outer wall at 9600 is beyond the continuum light cone of the sensor. The two carriers have m₁=.415626938 and m₂=.672498512 from mₖ²=(2−2cos(2πk/5))/8. Their ratio is φ=(1+√5)/2. Use A=.009208151015845567, W=70 and displacement A exp(−r²/(2W²)) cos(2πky/5), with velocity mₖ times the corresponding sine. Additional launches use k2 width 70/φ, k2 amplitude A/φ for similar energy, or .6 Gaussian of width .75W plus .4 of width 1.25W at fixed peak on both carriers.

At r=10 invert the matching DFT phase on each quiet twin via monotone PCHIP interpolation to get indicated age under each sign. Take half the positive minus negative shifts for the odd response. Compare that response with the analytic integral of the free wave at r=10 and with the k1 Gaussian. For each difference report the signed secant slope with largest absolute value over all integer endpoint intervals of duration ≥1000 inside 2000–8000. No interspecies frequency fit is used. All quiet records extend to 8010 to cover advanced readings. [Protocol](protocol.md), [hashes](freeze.sha256), scores (`scores.csv`).

## Principal results

At h=1, dt=.1 the ideal incoming integral at 8000 is 1.503977 and the largest ideal interval slope is 895.35 ppm. Energy columns give median and minimum rest energy inside radius 100 from 2000 to 8000, divided by total launch energy. Rates are ppm. The residual subtracts the free prediction. The final column subtracts k1 Gaussian indicated age before taking the maximum-magnitude slope.

| Carrier | Rest E100 median / minimum | Odd age shift at 8000 | Residual | Against k1 |
|---|---:|---:|---:|---:|
| k1 | .818 / .775 | 1.500663 | +4.95 | 0 |
| k2 | .625 / .587 | 1.502021 | +12.23 | −15.18 |
| k2 width 70/φ | .849 / .807 | 1.508727 | +3.00 | +6.29 |
| k2 amplitude A/φ | .678 / .665 | 1.508807 | +2.55 | +5.87 |
| k1 mixture | .828 / .792 | 1.505924 | +1.90 | −5.75 |
| k2 mixture | .626 / .554 | 1.497386 | −30.40 | −26.66 |

The k1 Gaussian residual reproduces R1118's 4.96 ppm. All phase traces remained strictly monotone. The minimum late modulus across the two pulse signs and rest was ≥1.24 times launch in the table. Median energy fractions passed the .5 localization gate. The even slope magnitude was below 1 ppm here. The narrower σ200 pulse gives a 36.43 ppm k2−k1 difference and final shifts .466408 versus .489363 against ideal .501326. Reducing the k2 Gaussian σ600 amplitude tenfold reduces its maximum residual from 12.23 to 1.22 ppm. The k2 residual and k2−k1 differential are different quantities.

## Numerical controls

The k2−k1 W70 signed worst slope is −15.18 ppm on 5142–6182, −14.46 on 5144–6186 when dt=.05, and −14.71 on 5148–6189 when h=.5 and dt=.05. The matched-width difference is +6.29, +6.30 and +6.30 respectively. These pass the numerical sensitivity condition in the protocol. The final W70 age difference changes from .00136 to .00041 to .00082, so its small endpoint value is a poor way to discriminate responses.

The [cadence extension](cadence.md) saved phases every .1 and evaluated the same integer endpoints. At h=1 dt=.025 the direct k2−k1 differential is −14.28 ppm. On 5150–6190 it is −14.09 ppm. The corresponding matched-width differential is +6.23 ppm worst case. The two mixtures compared directly give −31.15, −30.65 and −30.52 ppm at dt=.1, .05 and .025. The last extremum is on 6343–7443. At dt=.025 the positive and negative W70 signed responses separately give −14.27 and +14.36 ppm. Changing sampling cadence shifts the individual odd slopes by ≤.109 ppm, and switching the dense inverse to cubic splines gives changes below .00006 ppm. After subtracting the analytic incoming background from the pulse runs, the minimum inner-energy ratio on either sign remains above .554 across the dense cases. This subtraction is diagnostic and does not define a separately conserved energy. The mixture and matched-energy variants lack spatial refinement. Dense scores (`cadence.log`).

The finite spherical pulse, one sensing aperture, launch synchronization and choice of clock matter all affect the interpretation. A near-common total shift does not imply universal interval rates. The comparison cannot isolate the residual as a pure mass effect because the clocks also differ in binding, energy and internal motion. The protocol does not address static sources or infinite-duration limits.

Run `sh replay.sh` here to score saved base cases or add `full` to regenerate. Run `sh cadence.sh` for the extension. The initial protocol and solver were frozen before the launches. The scoring code was written during evolution before inspecting the results. All computation was local CPU.

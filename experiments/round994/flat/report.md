# R994 · Can five shape coefficients flatten clock age?

**No constant response exists in the tested first-order readout family.** Every species admits a smooth zero-area pulse that changes age while cancelling all five shape derivatives. The same pulse applied in a full nonlinear simulation reproduces the predicted odd shift to within half a microtime for the primary readout. A calibrated correction still improves average performance. Its reduction in earlier-window odd error relative to R941 was 1.97×, just short of the required 2×.

## Construction and obstruction

For R941's causal increment dC/(1+β·ΔF), ΔF subtracts the five isolated feature values at matching projected phase. At isolation the perturbation is δC minus the trapezoidal integral of β·δΔF against dC. The launch projection, isolated table and W reference coordinate are fixed. The derivative of mean inferred age over 2096–2176 is affine in β. This holds separately for each body even if all five coefficients differ by species. Age is measured in original simulation units using the isolated inverse as evaluator.

[Source](src.py) and [discrete adjoint](adj.cpp) repeat R987 with five independent derivative columns, h=1, dt=1/16 and the symmetric derivative of 16-knot calibration at knot boundaries. Combining these columns with R941 reproduces its archived sensitivity arrays to 2.4×10⁻¹⁴ absolute. The launch center signal b determines the unscattered radial wave through [H(t+r)−H(t−r)]/(2r), H′=b. The primary integration uses trapezoids on the adjoint grid. The calculation includes the body's scattered first variation.

On 1557 unit-area translates of the compact polynomial in the [protocol](protocol.md), let u be raw response and X the five columns. Target one is the point clock prediction. The primary ridge minimizes mean squared error of u+Xβ against one plus .001 times Σⱼ[sd(Xⱼ)βⱼ]². LS removes the penalty. Minimax minimizes maximum absolute error against one. No exposed age histories enter the fits. Coefficients and probe diagnostics (`training.txt`) include three other widths.

A stronger test allows *any* constant. Project 1−u off the span of [1,X] and normalize the residual w to sum of absolute entries two. Then w sums to zero and wᵀX vanishes. For any β the span of u+Xβ across translates must be at least |wᵀu|, since the positive and negative weights each sum in magnitude to one. Independent linear programming minimizes that span using a free constant. All columns are numerically resolved, with worst scaled condition number 123. Results below are dimensionless response differences multiplied by 1000.

|Clock|Raw span|R941 span|Ridge span|Minimum span|Dual lower bound|
|---|---:|---:|---:|---:|---:|
|W|9.313|1.597|1.220|.801|.491|
|M|37.343|11.375|8.362|7.253|3.986|
|P|45.153|154.531|5.241|3.965|2.275|

Exact polynomial integration (`exact.txt`) changes single probe responses by at most 3.54×10⁻⁸, reproduces the dual bounds shown and leaves scaled orthogonality errors under 4×10⁻¹⁴. These are numerical bounds for the stated discretization, interpolation derivative and readout family. A different reference, state-dependent weights along the isolated trajectory, additional channels or a detector with its own memory would require new tests.

## Independent signed evolution

Superpose probes with the species-specific w, normalize peak to one and apply ±.0031655. These are three different witnesses. Support is 155–1811. The exact primitive closes within 1.7×10⁻¹² and the fraction of power above .2 cycles per unit is below 10⁻¹⁶. The forward tangent (`forward.txt`) solves the R984 monopole directly with the analytic primitive. The nonlinear check (`measured.txt`) evolves initial data (H(r),b(r))/(2r) on top of the isolated state, in the R982 folded radial solver. It uses both polarities, fresh isolation and deployed phase interpolation. Entries are microtime, with odd half the difference and even half the sum of launch-relative age shifts averaged at 2096–2176.

|Clock|Adjoint, all β|Forward tangent ridge|Nonlinear raw odd|R941 odd|Ridge odd|Ridge even|
|---|---:|---:|---:|---:|---:|---:|
|W|−546.276|−546.276|−546.215|−546.258|−546.248|91.324|
|M|−3156.409|−3156.410|−3156.268|−3156.863|−3156.869|238.626|
|P|−2419.479|−2419.480|−2419.724|−2427.379|−2419.723|171.876|

For the frozen trapezoid-designed witness, all five direct forward readouts agree with the adjoint prediction within .009 microtime. The largest residual derivative for a unit feature coefficient is .0021 microtime. The P R941 nonlinear even shift reaches +2372.5, so the sign pair hides a substantial single-launch effect. The forward and nonlinear checks share the radial discretization. They establish agreement on this grid only.

## Historical transfer

R989 shell drives used h=1, dt=.04, R982 stretched shells h=.5, dt=.04 and R938 used archived plane pulses. Each uses its own matched isolated calibration with unchanged trained coefficients. Earlier windows include R989 at 1810–1890 and 1920–2000, R982 at 45–125 and 285–365 after clearance when the upper time is below 2176, and R938 at 740–900, 900–1072 and 992–1072. These correlated samples are a descriptive transfer check. Prior outcomes were known. Per-case scores (`scores.csv`) and aggregates (`evaluation.txt`) give RMS of window mean age shifts in microtime.

|Panel and statistic|Raw|R941|Ridge|LS|Minimax|
|---|---:|---:|---:|---:|---:|
|R989 terminal odd|6025|2783|742|463|315|
|R989 all windows odd|3973|2581|1268|1224|835|
|Earlier 42 odd|3741|2132|1085|1078|784|
|Earlier 42 even|668|370|210|197|190|
|Earlier 42 single signs|3801|2164|1105|1096|807|
|R982 late odd|4042|3000|659|524|522|
|R938 992–1072 odd|903|124|190|757|795|

The ridge passes the pooled R989 threshold and fails earlier windows relative to R941. The prespecified minimax comparator passes both pooled thresholds. No candidate dominates. For the R989 cancellation pulse M and P odd means went from +8 and −4 with R941 to +1180 and +932 with ridge. Earlier odd rate RMS also worsened from 6.11 to 9.56 ppm. Correcting one age statistic need not recover a stable clock rate.

Run `bash round994/flat/replay.sh` for archived scoring. Add `all` to regenerate derivative columns, tangent and nonlinear records. This needs the R987 raw kernels and observables, R984 isolated fields, R858 nonlinear executable and the archived evaluation files. Freeze (`freeze.sha256`) covers the primary design, weights and forecasts. The direct forward and analytic-primitive checks were added afterward.

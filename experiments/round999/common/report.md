# R999 · One pulse separates three corrected clocks

**A single zero-area input cancels all 15 first-order feature responses yet separates W and P by 3368.35 microtime.** Full nonlinear signed launches reproduce this gap within 3.17% on the design grid and within 4.65% at a smaller time step for every tested readout. Both meet the [5% criterion](protocol.md). The result is about the odd part under pulse reversal. On one polarity the original R941 correction even reverses which clock appears older.

![The pulse and evaluation window](wave.svg)

## Constrained prediction

Keep the R994 calibration, projected phase, h=1, time step 1/16 and mean accumulated age at 2096–2176. A microtime is one millionth of a simulation time unit. For each species q the first variation under a superposition of pulses with coefficient vector v is

    δage_q = ε (u_q + β_qᵀ X_q) v.

Here u is the raw derivative. The five rows of X come from R994's derivatives with respect to the five constant coefficients β. The calibration is fixed on the isolated body. The accumulator uses the increment dC/(1+β·ΔF) where ΔF is the difference from isolated shape at matching phase. This form explains the linear dependence on β at isolation. The pulse family contains 78 translates of a compact unit-area polynomial proportional to (1−x²)⁴ for |x|≤1, with x=(t−center)/50. Centers run from 205 to 1745 in steps of 20. The full signal is C³ and supported on [155,1795]. Its normalized peak is one. Signal diagnostics (`profile.txt`) place 99% of power below .0243 cycles per time unit.

[The solver](solve.py) convolves R987/R994 adjoint arrays with the polynomial and its analytic primitive, then imposes sum(v)=0 and X_q v=0 for all three clocks. Row centering of X uses the area constraint. Normalizing each row gives singular values from .01178 to 2.71450, condition 230.44, rank 16 and nullity 62. Optimization uses the SVD row basis. The winning solution's absolute area error is 3.5×10⁻¹³ or less, maximum normalized constraint residual 1.3×10⁻¹³ and maximum feature response 4.1×10⁻¹⁰ microtime per unit coefficient at ε=.0031655.

Sign symmetry reduces the objective to three linear programs. Within every unit interval the incident wave has degree at most eight. Bounding its nine Bernstein coefficients between ±1 guarantees the peak cap by convexity. Bounding its values only at integer times relaxes that cap and supplies an upper comparison. The achieved peaks were checked independently at the polynomial extrema. These numerical brackets concern this family and fixed geometry. They do not establish optimality over all smooth pulses.

| Pair | Attained gap | Relaxed upper estimate |
|---|---:|---:|
| W−M | 2132.138 | 2132.404 |
| W−P | 3368.354 | 3369.114 |
| M−P | 2432.353 | 2433.177 |

Forecast (`forecast.txt`) and input hashes (`freeze.sha256`) preceded new observations. All species use byte-identical drives. The forward tangent (`forward.txt`) independently evolves the scattered monopole with analytic free field. It agrees with the adjoint within .00001 microtime for all five readouts. The maximum derivative residual per unit coefficient was .000018. This independent dynamics check shares the observation derivative and radial stencil. No nonlinear observations were used for selection.

## Nonlinear test

Use the R982 folded nonlinear wave solver. Initialize the incoming scalar shell as ±ε(H(r),b(r))/(2r), H′=b, outside the isolated body, then evolve without forcing. The empty control (`empty.txt`) shows peak absolute center waveform error .00125 relative to nominal unit peak, RMS .00020, and integrated shift below .003 microtime. The same integrated bound held at dt=.04. Report elapsed age relative to matched isolation. Odd means half the difference between the two launches, even means half their sum.

| Clock | Linear forecast | Raw odd | R941 odd | Ridge odd | LS odd | Minimax odd |
|---|---:|---:|---:|---:|---:|---:|
| W | 249.705 | 249.876 | 249.642 | 249.794 | 249.763 | 249.677 |
| M | −1415.069 | −1415.759 | −1415.454 | −1415.014 | −1414.923 | −1414.646 |
| P | −3118.649 | −3119.711 | −3225.433 | −3118.704 | −3119.379 | −3119.021 |
| W−P | 3368.354 | 3369.587 | 3475.075 | 3368.499 | 3369.142 | 3368.698 |

The five readouts are raw calibrated launch projection, original R941 and the three R994 fits. The positive and negative launch W−P shifts using ridge were +3097.34 and −3639.65. R941 gave −1142.50 and −8092.65 because the P even component reached +4903.93. Some individual readings even fell below 100 microtime, including W raw negative at +3.07 and M raw positive at −26.51. No tested clock pair W−P was within 100 microtime on either sign.

## Limits and sensitivity

- At dt=.04 the odd gaps (`results.txt`) were 3422.98, 3524.90, 3344.12, 3302.46 and 3322.14. The fixed design can leak into the correction columns on a different grid. These runs support a large differential, without proving a continuum value.
- At dt=.04 half amplitude the largest gap discrepancy dropped to 2.30%. Full minus twice half in P odd was −79.11 for R941 and below one microtime in magnitude for each other readout. Higher-order effects in that correction are important.
- The conditioning check (`condition.txt`) gives sum of absolute input weights 8821.48. A one-part-per-million relative perturbation of each weight can shift the linear absolute age by up to 28 microtime if area leaks. The corresponding worst W−P change is bounded by .711 across the five detectors, via the weighted absolute sum of their differential sensitivities. Rounding each weight to three decimals changed the gap by at most .129, while breaking zero area and the strict peak cap slightly.
- This rules out universal first-order agreement for any constant five-vector within the specified readout and numerical model, even with separate vectors for each body. The nonzero difference shares the same external incident waveform across independent experiments. These are finite extended detectors with feedback from their own fields. The result leaves open other features, explicit dynamic memory, detector changes and a point limit.

Run `bash round999/common/replay.sh` to check the freeze and rescore. Add `all` to rerun optimization, direct tangent, signed simulations and controls. This uses R987/R994 derivatives, R984 and R858 local solver sources, the R858 nonlinear executable and the archived isolated profiles. The exact hashes assume the same optimization and numerical libraries.

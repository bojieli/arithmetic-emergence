# R535 — Local ordering without timestamps

On all 480 clean, closely spaced tests a local observer identified which of three shuffled frames came between the others. This determines order up to reversal. Coefficient and interval estimates required more information than order alone.

Take the two acceleration columns of the unpinned original R515 force separately. For each candidate middle, regress the outgoing increment on the incoming increment and the two acceleration columns, using the triangular integration of [R534](../../round534/duration/report.md). Demand three positive coefficients and full rank at each iteration. The ratio of the last two coefficients estimates the gradient strength relative to the nonlinear strength. The second coefficient determines duration in units fixed by setting nonlinear strength to one. We choose one endpoint orientation per middle. Those choices are arbitrary. The solver gets local simultaneous neighbor fields and the two operator shapes, with no velocities or timestamps.

| Test | Correct unique middle | Median interval error across panels | Median gradient error across panels |
|---|---:|---:|---:|
| Mixed short clean | 240/240 | .00036–.00038% | .020–.076% |
| Wave short clean | 240/240 | .00017–.00023% | .0024–.0048% |
| Mixed short noisy | 238/240 | .046–.057% | 10–17% |
| Wave short noisy | 240/240 | .21–.23% | 3.6–6.6% |
| Mixed long clean | 54/240 | .48–.89% | 11–75% |
| Wave long clean | 240/240 | .19–.28% | 3.7–6.9% |

Each row combines two locations and two gradient coefficients (1 and .64), with 60 trials per panel. Errors are ranges of panel medians among successful trials. Locations draw their own triples. Some frames repeat. The wave start is the deterministic R515 wave, reused despite the original plan for fresh starts. Mixed uses a fresh seed. Clean short intervals are .05–.15. Long are ten times larger. Noise is independent with standard deviation .00001. Large gaps often violate the positivity criterion on mixed fields. Positive solutions still show large coefficient errors. With no noise, wave orientation and duration are easier to recover than with noise. The results apply to these trajectories and their known force basis. A smooth short arc can already reveal its middle by distance alone. The key additional evidence here is estimating the intervals and force ratio.

Run infer.py here with the R408 environment. Output (`results.txt`) columns give state, gradient, gap multiplier, noise, location, correct, wrong, invalid, ambiguous, then median and 95th percentile percentage errors for time and gradient. Trials (`orders.csv`) include invalid cases.

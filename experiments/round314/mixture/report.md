# What can one infer if the pulse is a mixture of widths?

The first four measurements can coincide for different rules in this model. Eight measurements suffice to separate the target from every tested alternative even under arbitrary mixtures of the specified envelopes. The restriction to this shape family is essential.

## Model and orientation

A positive y step shifts the label by f(x mod 5), with x steps leaving the label unchanged. A unit square shifts it by f(x+1)−f(x). The 20 rules with constant nonzero differences form one rooted response class. We compare it with the remaining 3,105 lists reduced to 84 other representatives as in R302. The preparation is a grating on x,y multiples of five, label zero and a linear combination of the R304 product cos¹² envelopes. The coefficients are nonnegative and sum to one, and radii may be anywhere in [36,80]. The gain is an unknown nonzero constant of either sign. The free smooth equation is linear. All envelopes may be placed in a common side 160 box since the largest causal radius over the test is below 36. Hence the detector at the origin sees exactly the same mixture of the corresponding single-envelope responses.

The first reading at time 4 is below −.486 on the prediction grid even before comparing later times. The interpolation allowance is less than .00009. Orient the unknown signed gain by requiring this reading to be negative. There is no need to estimate its magnitude.

## A margin for mixtures

For each alternative form a vector w of eight coefficients with sum of absolute values at most one. Choose the vector maximizing δ subject to

    w·pⱼ≥δ,   w·nⱼ≤−δ,

where p and n are predicted target and negative responses at times 4,8,…,32. Index j runs over 1,025 uniform grid points in inverse squared radius. Declare the target only if every one of the 84 linear forms is positive. If the inequalities hold for all single envelopes, they hold for all allowed mixtures, including different mixtures on the two sides.

The smallest achieved grid margin is .00854194 for f=01034. Re-evaluation using an independently grouped spectrum verifies the inequalities. The coordinate curves are averages of cos(t√(A+uM)) with u=1/R², A the cell squared mass and M=α(1+K₀)π²|k|². Their second derivatives are bounded by t⁴E[M²]/12 as in R306. For the grating envelope E|k|⁴=130.5, giving a vector interpolation allowance of .00008889. Subtracting that and a further 10⁻⁷ numerical allowance leaves a margin above .00845 in launch units. Arithmetic uses floating point. The allowance is not a formal certification of the eigensolver or LP. Separation is verified directly using the resulting weights, so no optimality claim is needed.

The frozen forms pass all five finite radii 37,43,53,67,79 at d=1,2,4,16,64 with exact timing. With independent errors up to two microscopic ticks the smallest signed margins are .008786 at d=16 and .010165 at d=64. These follow by minimizing each linear form one coordinate at a time. At d=1 and 2 some target readings can be rejected. At d=4 at least one alternative fails its designated inequality under skew. Failing one negative rejection does not itself prove acceptance by all 84 forms. These tests concern mixtures of recorded individual boxes. They do not establish that mixed finite-grid launches in a common box must give the same readings.

## Explicit shorter records

At times 4,8,12 even equal gain can give indistinguishable positive and negative records. The target mixture has radii 39.924021 and 36.932184 with weights .91729234 and .08270766. The alternative f=01213 uses radii 53.563438,41.207030,36.932184 with weights .17864756,.28026400,.54108844.

At times 4,8,12,16 the target uses radii 80,39.325882,39.036720 and weights .01204471,.43144599,.55650931. The alternative f=01212 uses radii 54.317873,36 with weights .28170328,.71829672 and gain 1.00263592324. With the full values in solutions.json the direct unmerged spectral calculation gives maximum discrepancies below 2.2×10⁻¹² for these examples. No conclusion about the minimal number of samples follows from our limited shorter-record search.

The wider class of radial profiles in R316 includes smooth monotone examples that defeat all eight times. Thus this test should be interpreted as identification with a shape constraint.

Run sh replay.sh for scoring from archived arrays. FULL=1 sh replay.sh uses NumPy and SciPy for the linear program and spectral checks. Solver outputs can vary among degenerate optima.

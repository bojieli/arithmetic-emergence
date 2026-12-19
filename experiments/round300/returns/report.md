# A return at fixed physical time separates affine and nonaffine permutations

The counter shift on a Y move is f(x), where x is the current X coordinate modulo five. For f(x)=ax+b with nonzero slope, traversing an r by s rectangle in different orders changes the counter by a r s modulo five. This property fails in general for a nonaffine permutation. A single return value separates these classes in the tested family, which also includes constant f. The result requires a prepared periodic pattern and a calibrated clock. It does not infer the entire update from observation alone.

## Experiment

Set both initial slices to amplitude A at x=y=z=0 modulo five, with z the counter, and zero elsewhere. Repeat the same pattern along W. At physical time 56 observe the same position and label. For paired launches divide the difference of returns by 2A. The signal is a single real value. It is produced by an extended grating. R298's isolated short-time return had tiny contrast.

For this preparation, every fifth move acts as identity. The nearest spatial operator on the 125-state transverse cell is 4I−B, where B is the adjacency of the two signed X and two signed Y moves with their counter shifts. The predicted smooth free return is the origin entry on the diagonal of

    cos(t √[α₂K₀(4I−B)]).

Here α₂=1.0000092692679048 and K₀=.20890894205034952. Use the response at times 4 through 64 in increments of four to select the one maximizing the smallest predicted distance from the affine family. No finite-step observations enter this choice. With the stated decimal constants the degree-180 Taylor sum in the squared frequency has remainder bounded by (8α₂K₀t²)¹⁸¹/362!, below 10⁻⁶⁰. forecast.py evaluates these sums using exact rational arithmetic. This bounds the matrix-function computation, with no bound implied on the accuracy of the smooth model.

## Rule classes

Reflection of X and the relabeling z′=az+by with a nonzero map equivalent rooted preparations to each other. They fix the origin and preserve the initial data, free steps and projected interaction, including counter means. An arbitrary launch column can be moved to the origin by cyclically shifting the list of f values. The family already contains all such shifts. Exact enumeration gives five representatives for the 125 rooted rules. There are 20 affine permutations, three nonaffine classes of sizes 40, 20 and 40, and five constants.

At t=56 the predicted affine return is .292360. The other predictions are −.117877, −.099911, −.090367 and .502236. The smallest distance is .209876, compared with .154431 at the next best candidate time. Predict the affine class when the observation is within .104938 of .292360.

## Direct results and precision

In the full nonlinear control at d=64 and A=.01 the five normalized signed returns were .292246, −.117969, −.099799, −.090381 and .502528. The largest absolute discrepancy from the five smooth predictions was .000293. Every class was identified correctly at all seven refinements from d=1 through 64 when the question was affine versus other. The test does not identify the slope or intercept within the affine class.

Across d=16,32,64 the smallest distance to the wrong side of the threshold exceeded .1027 for the linear, signed and individual normalized launches at amplitudes .001 and .01. Including all detector skews up to two ticks, the smallest margin was .10092 without correcting the four-step modulation and .09971 with that correction. The intended .001 additive error criterion therefore passes with either convention. These margins are in normalized units. At amplitude .001 an unpaired absolute field error of .0001 already corresponds to a normalized error .1.

The experiment identifies the property only within the preselected set of permutations and constants. A repeated value of a nonconstant f outside this set could give the same classification. The separate R302 control addresses that issue. No natural process was shown to select this periodic preparation or infer its calibration.

Run sh replay.sh for exact class reduction, return prediction and scoring in standard Python 3. FULL=1 sh replay.sh also runs the nonlinear and linear controls with Clang C++17.

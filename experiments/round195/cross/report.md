# Recognizing the event and reading the difference from nine transverse positions

**A detector with no tick or operand input returned $ab-cd\bmod5$ exactly once on all 625 complete launches.** It observed a cross of nine positions, estimated the four sender strengths and filtered the neutral field stored during the preceding 792 ticks. Without the strength correction the same data yielded 254 correct answers, 120 wrong and 251 blanks. A separate late-entry test reduced the required stored span to 193 observations in the shortest successful arm.

The event is defined by the preparation. Its free reference is calculated for tick 797 in advance. Finding the corresponding configuration without being handed the tick is a limited form of event recognition. It neither defines time for arbitrary histories nor demonstrates a physical observer inside the model.

## What the detector receives

The R193 launch on the five-periodic tile is unchanged. A and C are point writes on y=0 at x=a,c. B and D are row writes on y=b,3d. The respective counter harmonics are 1,1,2,2 and axial frequencies are 0,1,0,1. Each launch has four independent strength factors uniform on [.75,1.25], one random phase common to each pair and an additional random phase shared by the two right waves. D carries the known .181 radian offset. No labels, input strengths, time index or start index are arguments to the streaming sensor.

At each observation the sensor receives all 25 counter and axial values at each position in the union of y=0 and x=0. This is 225 real scalars per tick. It uses the entire five-site period along each of the two lines. The detector is spatially restricted, and its data still require synchronized samples across an extended set. The simulator records the tick of an event separately for scoring.

For counter mode m and axial mode k, calculate
$$
F_{mk}(x,y)=\frac{2}{25}\sum_{w,z} u(x,y,w,z)e^{-i\delta(mz+kw)},\qquad \delta=2\pi/5.
$$
The two k=0 sections run along y=0. The two k=1 sections run along x=0. In the free equation, moving the point from column zero to column a induces the gauge shear $z'=z-ay$, which is trivial on y=0. Thus the measured section is just translated in x. Changing the input row translates the second section in y. The free profiles at zero labels consequently supply references for every launch. The calculations in prepare.py evolve those free modes with the full original four-tick recurrence. Mode mixing in the nonlinear problem is allowed to break the prediction.

## An event without reading the simulation clock

For each five-entry complex profile f define
$$
P=\sum_j|f_j|^2,\quad
C=\frac{\sum_j|f_j|^4}{P^2},\quad
R_\ell=\frac{\Re\sum_j\overline f_j f_{j+\ell}}{P},\quad\ell=1,2.
$$
Each of the twelve numbers C, $R_1$, $R_2$ across the four modes is invariant under a cyclic translation, global phase or nonzero gain of that mode. No translation needs to be inferred. A power below $10^{-8}$ of the four-mode sum vetoes the event. The free distance from the target to its nearest other tick through 1600 was .03926939 at tick 796. The gate was fixed at 45% of this, .01767123. An event is any sample within that radius. The sensor continues scanning after a trigger.

In the primary 625 trials all target distances were below .003157 and all other distances exceeded .039927. Every history had a single trigger at 797. Across 500 distinct single-omission trials no event fired. In all 25 zero-coupling trials the event fired once and yielded no number. The free profiles can mark timing even when there is no interaction carrying the arithmetic signal.

## Strength correction and stored observation

A ring buffer stores the mean of $F_{01}$ on y=0. At a trigger it takes the last 100 samples at stride eight, including the current sample. The required history spans 793 ticks. The real R189 weights in filter.json come from the leading-order forced neutral equation for all launch pairs. They require no measured gain fit. The weighted complex sum is divided by the nominal $.032\times .1^2$. Its magnitude is R.

For mode j estimate $s_j=\sqrt{P_j/P_j^{\rm free}}$ from the target-event power at nominal strength. Set $A=s_1s_2$, $B=s_3s_4$. At leading order the measured magnitude is
$$
R=\left|A e^{i\delta ab}+ B e^{i(.181+\delta cd)}\right|.
$$
The unknown common right phase drops out. The corrected equal-strength radius is
$$
R_*=\sqrt{\max\left(0,2+\frac{R^2-A^2-B^2}{AB}\right)}.
$$
Choose the nearest of $|e^{i\delta k}+e^{.181i}|$ for k=0,…,4 if the residual is below .09. The largest relative strength error was .001517 or less in the primary set and the largest corrected radial error .004724 or less. This measurement returns a difference, with no individual product phases identified.

## History, late arrivals and recurrence

The primary start tick is uniform in 0…5. At an entry of 6 even an exactly detected event at 797 lacks one sample needed by the 100-weight filter. A distinct follow-up recomputed weights for the final 50 and final 25 samples by the same linear equations. It did not truncate the original weights. The implementation selects the longest available filter solely from buffer occupancy. Both shorter filters retain the six independent row constraints. The 25-sample absolute weight sum is 4,793 versus 519 for 50 samples. This increases sensitivity to coefficient errors.

- Among 625 fresh trials with sensor start ticks 6…605, 406 used the 50-sample filter and 219 used the 25-sample filter. All 625 gave one correct answer. Their maximum corrected radius errors were .00901 and .03990 respectively. The 500 omission and 25 zero-coupling controls all stayed numerically silent.
- When observation began in 606…796, all 25 cases recognized the event and explicitly refused arithmetic. The shortest implemented filter requires 193 consecutive observed ticks to select 25 at stride eight. No lower bound on physically necessary history follows.
- The 25 launch records that previously produced 22 extra timing triggers under R192 were matched exactly. Over ticks 0…32,000 the cross detector recognized only the target in every case and all answers were correct. On 25 newly sampled tuples with new phases and strengths, scanning from ticks 0…5 through tick 64,000, all targets were correct with no repeats. These are finite horizons. The repeated transverse geometry and finite observation span preclude any inference of universal uniqueness.

## Verification

The peak physical displacement over the primary, matched and independent long groups was below .153. Independent direct summation on a raw cross trace at entry ticks 0, 5, 6, 405, 406, 605, 606 and 797 agreed with the circular buffer values within $1.23\times10^{-15}$ and powers within $7\times10^{-18}$. Entry at 798 produced no trigger through 1600 in that check. The exact matched job records were checked against group index seven in R192 during preparation. The present replay reconstructs them from the same deterministic seed.

Run `sh replay.sh` to regenerate the analytic filters and gate, rescore saved events and repeat the buffer checks. Use `sh replay.sh --fresh` to regenerate all trajectories serially. Python standard library, C++17 and system LAPACK are used. Byte checks are specific to the numerical environment. Primary and late-entry plans appear in protocol.md and late.md. All event records, including silent trials and gate distances, are retained in observations.jsonl and late.jsonl.


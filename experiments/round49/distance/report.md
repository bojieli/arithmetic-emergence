# Does one distance calibration transfer to unfamiliar signals?

**The preregistered test failed.** At noise standard deviation 0.001, a common waveform decoder placed 37.71% of 5,632 measurements within one edge of the chosen graph distance. A calibrated first-crossing time reached 44.87%. The target was 90% for each new pulse type and 80% for each directional group. No new type or direction passed. An exact causal bound still holds.

## What the distance means

Each station has visible coordinates x,y,w modulo 20 and five internal channels z. A move increases x, increases y while adding x to z, or increases w. Include the inverses. The minimum number of moves from the origin to **any channel** at a station is the sum of its three minimum cyclic coordinate separations. This is a metric on the visible stations. The experiment asks whether different pulses and their common detector can recover that metric.

Each launch uses the same real wave rule at time step 0.2. Write A for the six-neighbor sum. Update all 40,000 sites by

$$
u_{n+1}=2u_n-u_{n-1}+0.04[Au_n-7u_n+0.1u_n\log(\max(u_n^2,10^{-100}))].
$$

The detector reports the root mean square over the five channels at each tick. Each source is confined to the visible origin. The two calibration pulses have unit root mean square and zero previous frame. One is uniform over z, the other occupies only channel zero. See `preregister.md` for the prospective split, launch definitions, decision thresholds and uncertainty procedure. The checksum is local and has no independent timestamp.

## A precise limit on arrival timing

Let d be the visible distance and $a_j$ the number of shortest d-step paths from channel zero ending in channel j. For current source profile f, the field at the receiving station vanishes before d. At d its channel z equals

$$
0.04^d\sum_{j=0}^4 a_j f_{z-j}.
$$

Only an incoming neighbor at distance d−1 can contribute. The local nonlinear terms vanish before arrival. This induction still works when the source also occupies the previous frame. Independent breadth-first counts and direct numerical evolution agree within $1.5\times10^{-14}$ relative error for nonzero front magnitudes.

For a positive profile, or one supported on a single channel, at least one component arrives at d. For $f_z$ proportional to $\cos(2πz/5)$ the leading response vanishes if the counts are all equal. Conversely, the polynomial with these five integer coefficients must be a multiple of $1+x+x^2+x^3+x^4$ to vanish at a primitive fifth root. Thus equality of counts is necessary too. This cancellation occurred at 157 of 454 locations, including 58 of 176 test positions. It erases the leading response. Later times include longer paths and nonlinear mixing. The conclusion concerns the first available tick only.

## Position and pulse holdouts

Group visible coordinates by sorted absolute triples. This keeps permutations of the same triple together. Of 454 representatives, 278 calibrated the decoder and 176 from 69 groups were held out. Noiseless calibration traces cover ticks 0 through 100. For testing, independent Gaussian noise enters each channel before the detector takes its root mean square. Subtract the known variance from the squared reading, clip at zero, then take its square root. The decoder chooses the nearest unit-normalized calibration trace without receiving the launch identity. The timing control maps each first threshold crossing to a median calibration distance. A missing crossing counts as a failure.

At the primary noise level, eight repetitions per location give 1,408 trials for each new preparation. The fractions within one edge were

* 38.49% for a positive mixture with twice the amplitude in channel zero.
* 34.45% for the signed cosine harmonic.
* 37.29% for the uniform pulse prepared with equal current and previous frames.
* 40.63% for the localized pulse shifted to channel two at amplitude 0.7.

Pooling these four preparations gives 1,216 exact distances and a mean absolute error of 2.43 edges. The 95% percentile interval for the within-one fraction is 32.15% to 43.52%. The timing control missed 587 measurements and its interval is 39.14% to 50.81%. These intervals resample sorted placement groups 1,000 times. The repeated noise draws and directions share one graph. This is a placement sensitivity analysis, with no inference to independent universes.

Along X the waveform decoder reached 35.63% within one edge, along W 25.00%, on equal XY diagonals 42.41%, on equal XW diagonals 58.48%, and elsewhere 37.03%. Each axis contributes only five locations. Even at zero noise the pooled new-pulse fraction is 40.06% by waveform and 73.72% by timing. There is a substantial failure of transfer before adding detector noise.

## What remains ambiguous

The full distance to channel zero happens to equal visible distance for every sampled receiver. Performing all y steps before x steps realizes this endpoint directly. This comparison cannot distinguish those targets. Euclidean separation differs at 166 of 176 test stations. Scoring the same graph-trained decoder against Euclidean separation gives 13.51% within one unit. This is a target mismatch check and supplies no independently fitted Euclidean model.

At visible position (1,0,0), full distances from source channel zero to the five channels are 1, 3, 5, 5 and 3. A uniform launch remains uniform across the channels under the update, so the hidden endpoint cannot be identified by that signal. The odd field law also means a sign reversal of the entire launch gives exactly the same root-mean-square history. The simulation checked this sign symmetry through every recorded tick.

## Additional diagnostic after the registered analysis

Give the waveform decoder calibration examples at **every** receiver, retaining the original two calibration pulses. At noise standard deviation 0.001 the familiar pulses now recover 2,816 of 2,816 distances exactly. For the four new preparations just 64.97% fall within one edge. In particular the positive mixture reaches 96.73%, while the changed previous frame reaches 36.86%. This separates receiver coverage from the independent dependence on launch history. The added control does not alter the registered verdict. The numerical result rules out the tested common estimator at the stated tolerances. It does not rule out stronger inverse methods.

Run `python3 run.py` with a C++17 compiler. The script checks the plan checksum, executes the CPU solver, verifies front amplitudes and writes `results.json`. The primary outputs were identical before and after adding the extra diagnostic. Repeating the full run reproduced the same file locally. The C++ standard library's Gaussian generator may vary across platforms.

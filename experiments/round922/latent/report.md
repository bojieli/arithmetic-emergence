# R922 · A smooth phase reference for disjoint W and M observations

**The strict four-schedule test passes under bounded dropout.** The original phase coordinate gives zero passes in 100 fresh dropout panels. Correcting the shape of the isolated W orbit gives 94. Counting each pooled arrival as one equal interval gives zero. The measurement needs isolated reference readings alongside each exposed clock, but the four exposed signals never share a post-launch acquisition.

## Observable and assumptions

Use [R916](../../round916/async/report.md) fixed-site records. For each source shift j versus zero, assign W₀, Wⱼ, M₀ and Mⱼ to four disjoint schedules. The same schedule assignment is reused for j=1…4. At each local acquisition the inputs are the exposed clock, the two isolated clock phases and the isolated W projected amplitude. All streams share launch and channel labels. Isolated histories come from separate identical simulations sampled on the appropriate schedule. These conditions retain local simultaneity with reference clocks. The four-way test does not make all ten exposures and their reference controls mutually asynchronous.

Each reading projects the 125 real channels at the fixed site onto the k=2 counter sector and takes the complex overlap Z with the same record’s launch direction. Unwrap angle increments in acquisition order. Sort isolated (w,m) pairs by w, removing the duplicated launch and checking monotonicity of both phases. Use only the completed portion up to the smallest current w reported across streams. All measurements after this merge use phase distances. No timestamps, evenly spaced indices, velocity, fitted rate or source-phase prediction enter the estimator. In particular, picking sixteen surrounding measurements for interpolation uses their phase positions as the interpolation coordinates.

## Correct the reference using the orbit

Development diagnostics (`probe.txt`) showed twice-per-turn variation in the projected radius and angular speed. For a centered ellipse in polar coordinates the inverse squared radius is quadratic in the unit direction, giving

    |Z|⁻² = a + b cos(2w) + c sin(2w).

At each W angle, regress the inverse squared radius onto those three functions with coefficients allowed to vary quadratically in neighboring phase differences. Use Gaussian width 2 rad and truncate at ±10 rad. Take the fitted coefficients at the center. Define

    e = (b + i c)/(a + sqrt(a²−b²−c²))
    C = unwrap arg(Z + e conjugate(Z)).

The squared magnitude of the transformed signal is proportional to |Z|² times the fitted angular function. This makes the ideal ellipse circular. A circle need not rotate uniformly. This transformation is an empirical way to suppress phase modulation, without a derivation of a uniform time law. Check the ellipse is positive definite and C increases, then register C to zero at launch.

For an exposed angle p, use the pooled isolated phase of the corresponding species as an interpolation coordinate. Evaluate C at p using eight reference points on either side, and subtract the simultaneous isolated C. These four individual shifts are interpolated onto W₀'s C labels using two points on either side. Form the Mⱼ−M₀ contrast minus the Wⱼ−W₀ contrast. Interpolation never extrapolates beyond available support. The online estimator has latency. Repeating with four truncated input prefixes on up to ten masks per family gave exactly the same supported outputs. At those checkpoints the most recent complete output lagged by up to 51 original frames.

## Frozen validation

[Validation choices](validation.md) followed development (`trial.txt`). The evaluator measures twelve contrasts against [R899](../../round899/phase/protocol.md), using three nominal arrival intervals per shift. The primary slope is differential C per C, multiplied by a million. Only the evaluator selects samples by the original interval timestamps. Scoring rates in external time with R890 calibration gave the same pass counts. As before each panel requires RMS below 1 ppm and correlation above .8. Rejected panels count as failures. Threshold for the two primary families is 90/100.

| Schedule | Ellipse passes | Raw W passes | Equal-rank passes | Median valid RMS ppm | Median correlation |
|---|---:|---:|---:|---:|---:|
| Four regular slots, all assignments | 24/24 | 0 | 24 | .472 | .9979 |
| Random adjacent swaps | 95/100 | 0 | 100 | .555 | .9924 |
| Bounded dropout | 94/100 | 0 | 0 | .516 | .9948 |
| Remove every seventh arrival | 100/100 | 0 | 0 | .546 | .9964 |
| Unrestricted 10% dropout | 43/100 | 0 | 0 | .565 | .9937 |
| Bounded dropout plus swaps | 1/100 | 0 | 0 | .897 | .9746 |

In bounded dropout, deletion proposals have probability .10 and accepted deletions are at least three pooled arrivals apart. Retained samples are assigned cyclically. Both main families have gaps no larger than six original frames per exposure. On bounded dropout raw W has median RMS 38.3 ppm and equal-rank 1122.3 ppm. The corrected result differs from the measured R36 contrasts by .406 ppm median RMS. Results concern shift differences and do not establish absolute aging. All panels are alternative observations of existing histories.

The first four families had no rejected masks. In the last two families only 46 and 1 of 100 respectively passed the monotonicity gate. Their median errors condition on this small surviving subset. All validation results (`validation.txt`) and per-mask scores (`validation.csv`)

## Additional assumption and limits

A [separate test](winding.md) replaces principal increments by forward increments modulo a full turn. This assumes no true backward motion and fewer than one turn per gap. On fresh seed 924 it gives 97/100 for bounded dropout, 82/100 unrestricted, 83/100 mixed, 45/100 at 20% unrestricted removal and 2/100 at 35%. No inference from ordered samples alone can exclude missed whole turns. Stress results (`winding.txt`)

As an interpolation sensitivity check, random offsets of .05–.95 frames were subtracted from each retained post-launch coordinate and complex projected waveforms synthesized by cubic interpolation of the archive. These coordinates went only to the generator and evaluator. The phase estimator passed 93/100 adjacent-swap panels and 92/100 bounded-dropout panels. These are synthetic fractional observations of the saved solutions, without new physical trajectories or independently simulated acquisition clocks.

The result is conditional on a smooth ellipse, dense enough paired isolated controls, a fixed launch projection with nonvanishing overlap and a correct branch choice for winding. Independent reference-clock noise, arbitrary sampling gaps, removal of the reference pair and a physical apparatus realizing the shared standard remain untested.

Run `sh round922/latent/replay.sh` from project root. [Implementation](validate922.py) and [additional stress test](winding.py).

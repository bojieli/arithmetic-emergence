# R890 · Is the reversal visible to a causal clock?

**Yes, for the sign of the broad M−W reversal.** At a single fixed site the current and three previous observations suffice to recover the three dense interval rates to within 1 ppm of [R860](../../round860/memory/report.md). A trailing average over one W turn gives one transition from positive to negative accumulated lead at 925–926. This procedure needs four coordinated phase streams. Whole-cycle counts alone fail. Exact crossing times and short oscillations depend strongly on interpolation.

## What is observable without timestamps?

Use R860 saved channel vectors at the original center (entry 0 of each .npy). At each acquisition the observable is the cumulative principal angle of the complex inner product of consecutive k=2 projected vectors, as in the R860 reducer. Register at launch. The comparison receives four numbers w,m,a,b per acquisition, the isolated W and M phases followed by the pulsed W and M phases. A second readout derives an oriented plane from just the first two channel-mean-subtracted samples, without a prescribed channel graph. Neither uses a known rate.

If the isolated phases increase, the signed quantity

    D = F(b) − a,    F = w ∘ m⁻¹

is positive exactly when the M pulse phase has reached a later isolated-clock event than the W pulse phase. F is a curve in phase space. A common monotone reparameterization of time leaves this comparison unchanged. The sampled version W4 interpolates w as a cubic polynomial of m using the latest four pairs, evaluating it at the current b. At all dense fixed-site samples after 540 the pulsed phases trail their isolated values by .138–.162 rad and isolated steps exceed .364 rad. Thus the target lies inside the last gap. W4 needs no extrapolation there. Isolated phase monotonicity, matched launch, simultaneous pair observations, stable phase correspondence and sufficiently fine sampling are material assumptions.

For a phase-only trend available at every acquisition, fit D against w over the trailing eight W turns. The reported checkpoint signs use the last available sample at or before each deadline. No clock time, rate, amplitude, derivative or future reference is passed to this calculation. **The evaluator alone** assigns checkpoints, fits R860 time-window rates and expresses differences in microtime by dividing D by the isolated W rate .407328 measured over the full record. This scaling is approximate because the isolated rate varies during a cycle. The strict W4 detector passes prefix equality checks (`checks.txt`) at five cuts. The R36 path control reconstructs archived phases to within 1e−8 rad.

## Dense results

Slopes in ppm are evaluated over 540–720, 720–900 and 900–1080. RMS compares accumulated ages over 720 onward to R860's R36 full-record cubic phase inverse. W8d3 estimates a **past** observation, using eight isolated samples ending three observations later. It can emit on the current acquisition with latency three. Its last reported event is 1077. W4 and all trailing averages use no subsequent sample.

| Fixed-site estimator | Early | Middle | Late | RMS microtime | Sign changes after 720 |
|---|---:|---:|---:|---:|---:|
| R860 moving R36 reference | +17.20 | −24.65 | −17.19 | 0 | 3 |
| Whole turns | +6074 | −1878 | −7020 | 3687888 | 38 |
| Phase difference divided by each mean rate | +10.2 | −17.7 | −24.4 | 18692 | 90 |
| Two-point linear | +17.2 | −23.2 | −18.9 | 4471 | 77 |
| W4 cubic primary | +16.98 | −24.84 | −16.33 | 1026 | 25 |
| W4, trailing one turn | +18.44 | −23.31 | −18.07 | 243 | 1 |
| W8d3 delayed | +17.37 | −24.59 | −17.74 | 88 | 1 |
| Launch plane W4 | +16.46 | −25.23 | −16.20 | 1212 | 33 |
| Launch plane W4, trailing one turn | +18.06 | −23.43 | −17.84 | 228 | 1 |
| Rolling learned R810 W4 | +28.6 | −36.2 | −27.7 | 2790 | 19 |

W4's age estimate goes from +5622 at 720 to −1422 at 1080, versus +4886 to −1800 on R860. The [exploratory one-turn average](trend.md) integrates piecewise linearly over exactly 2π of trailing isolated W phase. Its single crossing at 925–926 follows R860's final crossing at 921–922. W8d3 crosses at 920–921, reported three arrivals later. Neither recovers the full three-crossing pattern. R860's own endpoint audit found substantial sensitivity to the last calibration samples. RMS here compares readouts, without establishing the ground truth at those endpoints. The R36 path W4 gives +16.8, −24.9, −16.2 and RMS 1023. The fixed-site substitution accounts for little of the W4 residual.

The online eight-turn trend at the three checkpoint arrivals gave +9.22, −30.38 and −10.19 parts per million of W phase for W4. Launch-plane W4 gave +8.60, −30.67 and −9.73. These longer trailing phase windows differ from the evaluator's time intervals. Their signs can be read during the experiment itself.

## Is regular sampling necessary?

[Protocol](protocol.md) fixes seed 890, 100 shared masks per gap range. Regenerate channel phases from retained observations. Label a rate transfer successful when the evaluator finds all three signed rates within 4 ppm of R860. The separate trend test reads signs +,−,− directly from trailing phase slopes. For delayed methods it uses the latest past event available by the deadline. Age signs require positive at 720 and negative at 1080, on the same deadline convention.

| Phase comparison | Max gap | All rates within 4 ppm | Trend signs | Age signs |
|---|---:|---:|---:|---:|
| W4 | 2 | 8 | 66 | 39 |
| W4 one turn | 2 | 8 | 61 | 93 |
| W8d3 | 2 | 100 | 100 | 100 |
| W8d3 launch plane | 2 | 100 | 100 | 97 |
| W4 | 5 | 0 | 9 | 7 |
| W8d3 | 5 | 5 | 68 | 76 |
| W8d3 launch plane | 5 | 4 | 60 | 70 |

The frozen primary can still give all three broad **evaluator** slope signs on all 100 gap-2 masks. Its online sign reliability is weaker. Median accumulated-age RMS at gaps 1–2 falls from 5642 for W4 to 374 for W8d3. Every-second-frame W4 misses the late sign of accumulated age and estimates the late rate at −6.3 ppm. Even perfectly regular observations can therefore be too sparse.

Inverting each phase against sample index separately assumes uniform cadence. Dense four-point inversion of that kind gives +17.8, −24.9, −17.1 ppm. At gaps 1–2 it meets the 4 ppm target on zero masks and gives median RMS 17610 even with the evaluator supplying average interval. The direct map F does not require regular spacing. Its polynomial accuracy still depends on resolving the underlying within-turn modulation. A crossing cannot be located from ordering alone inside an unobserved interval. Different monotone continuations can order a and F(b) oppositely. Neither exact continuous time nor independently sampled clocks are recovered.

## Transfer and replay

[Secondary transfer](transfer.md) to [R863](../../round863/third/) P−W gives +24.63, −21.38 and −30.23 ppm for W4 compared with R36 +24.47, −20.51 and −29.58. W8d3 gives +24.59, −20.45 and −30.00. The launch-plane W4 maximum difference is 2.05 ppm. See transfer checks (`transfer.txt`). For [R865 reverse M−W](../../round865/reverse/) the pulse **leads** isolation by .139–.162 rad after 540. Immediate W4 therefore extrapolates. Slopes −14.48, +26.42, +15.07 ppm differ by up to 3.69 ppm from R36 −16.19, +26.08, +18.76 through 1079. The launch-plane analogue misses the 4 ppm criterion at 4.07. Accumulated-age RMS on the charged readout is 4018 microtime for W4, 474 for one trailing turn and 101 for delayed W8d3. Waiting three observations restores bracketing and gives −16.05, +26.18 and +18.83 ppm, within .15 ppm. Launch-plane W8d3 is within .33 ppm. These comparisons cut the R36 reference at 1079 because it lacks enough isolated support for the final leading pulse sample. W8d3's final estimate pertains to 1077.

Run `sh round890/count/replay.sh` from project root. [Comparison and scoring](count.py), summary (`summary.txt`), fixed-site paths (`paths.csv`), [online trends](trend.py), trend results (`trend.txt`). In trend.csv the code −3 denotes delayed W8d3. The original scores.csv endpoint check uses the first retained event at or after 720. The online check in trend.csv uses the deadline convention above.

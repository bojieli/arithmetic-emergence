# R916 · Phase contrasts with disjoint observations after launch

**The five source shifts can be sampled on disjoint schedules if every acquisition contains a local W/M comparison and its two isolated reference readings.** The initial test failed. After changing the order of interpolation and fixing the phase projection at launch, all 120 assignments of regular five-way schedules and all 100 fresh irregular five-way schedules passed the R899 criterion. The stricter test assigning the W and M exposures separate schedules failed with phase alone.

## Data and scope

Use [R914's records](../../round914/causal/report.md) at the fixed launch site. Shift 0 uses the R840 exact rerun, shifts 1–4 use R899. R860 supplies two shared isolated reference histories. Only retained samples from each stream enter the detector. After a common launch the five-way panels partition observed arrivals, so no two shifts share any observation. In the pair panels, shift 0 has one schedule and all other shifts use its disjoint complement. The test contrasts each of 1–4 with 0.

For each shift and retained arrival let w,m be isolated W and M phases, a,b their exposed counterparts. The four readings correspond locally. These simulated references are identical across shifts and supplied separately. Each phase uses the k=2 projected complex 25-vector Z from 125 simultaneous real channels. For confirmation use the unwrapped argument of the inner product of the launch and current Z. This avoids the dependence of successive-overlap sums on the intervening sample sequence. It requires a known counter projection, stable launch direction, nonzero overlap and sufficient cadence to resolve turns.

## Initial failure and change of order

The [initial test](protocol.md) interpolated the two individual exposed-minus-isolated phase changes against w onto the shift-zero sample locations. It then applied a common isolated map. In the odd/even assignment this gave **11.97 ppm** RMS on the 12 predicted contrasts. R890's original per-schedule W4 followed by interpolation gave 4.93 and delayed W8d3 gave 1.30. Reversing the two schedules gave 7.98, 3.67 and 1.17. All failed the 1 ppm limit. Wider gaps of up to nine samples also caused ambiguous unwrapping. Initial results (`initial.txt`)

The two large individual phase changes retain modulation within each turn. To avoid interpolating these separately, perform the local cancellation first.

1. Pool the isolated (m,w) pairs from participating schedules, using the common launch once. Sort by m, checking consistency of the order in w. Stop at the smallest latest m among the schedules. Later observations cannot insert knots into this completed interval.
2. Interpolate w as F(m) using four isolated knots on either side of the query. For each local exposure compute D = F(b) − a. This is the small residual between clocks measured in W radians.
3. Interpolate D versus w with two knots on each side onto shift 0's isolated W phase labels. Subtract D₀. Report only where all knots are available. No common post-launch acquisition is required.

The pilot (`merged.txt`) with successive overlaps passed 12/30 irregular two-schedule panels using eight reference knots. Launch projection (`projection.txt`) passed 30/30. This choice was then [frozen for new masks](validation.md). No input timestamp, acquisition index as duration, fitted phase rate or source-phase prediction is used in the validated map. This is delayed causal estimation. Prefix checks at four truncations on the first ten panels of each family showed zero change in emitted values. The most recent complete estimate lagged the checkpoint by at most 24 original samples over these checks. This lag is measured by the evaluator.

## Results on new schedules

Each score compares slopes against shift 0 across three nominal arrival windows (0–100, 100–200 and 200–280), giving 12 contrasts. Pass requires RMS below 1 ppm and Pearson correlation above .8 with the frozen R899 prediction. The evaluator selects retained shift-zero samples in the same windows and fits directly, with at least five usable samples per window. This differs from R899's spline resampling. One evaluation fits against timestamps using the R890 external conversion to microtime. A second fits D against isolated W phase without even that conversion, retaining the evaluator-selected windows. Pass counts agree.

| Panel | Passes | RMS 5th / median / 95th ppm | Median correlation |
|---|---:|---:|---:|
| Random complementary pairs, gaps 1–3 | 100/100 | .312 / .456 / .644 | .9980 |
| Five-way stride 5, all assignments | 120/120 | .289 / .436 / .623 | .9972 |
| Five-way random adjacent swaps, gaps 3–7 | 100/100 | .365 / .581 / .825 | .9853 |
| Complementary pairs with missing pooled observations | 61/100 | .400 / .870 / 1.647 | .9742 |

The last panel deletes observations with probability .10, prevents consecutive deletions and partitions the remainder into irregular pairs. Pool density matters. The other panels have locally irregular readings but their union recovers the full original grid. Identical launch conditions, noiseless records, monotone reference phases and a shared baseline are substantial inputs. This experiment validates only differences between shifts, without a test of absolute age or late scalar bias. The panels reuse the physical histories. Scores (`validation.csv`) and [code](validate.py)

## When the two exposed clocks are also asynchronous

A stricter [control](strict.py) assigns W₀, Wⱼ, M₀ and Mⱼ the four distinct slots in a repeating block. Both isolated clocks accompany each individual exposure, but the two exposed clocks are never measured together. The two separate phase lags must now be interpolated before cancellation. With the pooled reference map and four knots on each residual curve, **0/24** assignments pass, median RMS 23.57 ppm. A harmonic phase correction learned from the first 12 isolated W turns also failed to generalize. Checks (`strict.txt`) and harmonic trial (`intrinsic.txt`)

When every pooled observation is known to be equally spaced, the sorted reference rank acts as an implicit time coordinate. Mapping the two exposed phases separately into that rank gives 24/24 passes at stride 4 with median .51 ppm. An exploratory 12-knot variant (`refine.txt`) passes 73/100 random adjacent-swap panels. Removing 10% of pooled arrivals makes equal-rank spacing invalid. Only 40/100 panels retain monotone unwrapped signals and zero pass. Rounding isolated phase increments to integer multiples of an inferred step restores 32/100 and explicitly assumes an underlying clock grid. These are cadence-based controls.

The data therefore support disjoint measurement **across source shifts**. They do not establish a fully independent four-clock comparison without local pairing, an intrinsic source of reference clocks, or arbitrary continuous asynchrony. Between sampled knots, distinct monotone reference curves can agree at every observation and produce different subcycle readings. A smooth interpolation model and adequate density are necessary for this inference.

Run `sh round916/async/replay.sh` from project root. The scripts use only local archives.

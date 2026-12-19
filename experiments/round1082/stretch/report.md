# R1082 · Scoring the doubled return

**The doubled M and P return experiments both crossed the predicted full and second-half limits at dt=.02.** The finer M control (`progress.log`) confirmed both excesses. These excesses are discrepancies from a conditional incident-field bound for a calibrated phase readout. They do not show a violation of causality.

| Profile | Full forecast | Full measured | Second forecast | Second measured |
|---|---:|---:|---:|---:|
| M | 191.714 | 182.750 | 367.011 | 364.817 |
| P | 240.691 | 227.778 | 296.603 | 287.101 |
| M at half time step | 191.714 | 182.414 | 367.011 | 364.689 |

In millionths of a time unit. Halving the step changed the M full and second excesses by −.336 and −.127 respectively, within the predeclared tolerance of 30. The finer rest and driven waveforms were independently verified. W gave −65.563 and +36.766. At the original duration both M and P full excesses were negative. The observed effect therefore depends on the duration of the excursion. Scores (`score.log`) · [Protocol](protocol.md).

## Snapshot and local replay

From this folder, run sh snapshot.sh to read progress, retrieve completed pairs and score. It reads only /public-tools/r1082 via mier-connect ssh on cloudml, cloudml2 and cloudml3. It verifies the per-host dispatch manifests and six simulation file hashes. Each GPU must have a DONE line and a complete .txt and .npy pair. The frame count during a run is an approximate lower bound from complete groups of six flushed text lines. No partially written waveform is fetched.

The remote filenames omit dt. Records are installed under dt02 or dt01 according to dispatch.log and verified host manifests. The completion marker for each pair records host, GPU, job, step and hashes. The fine M drive on cloudml3 must use the fine M rest on cloudml2. The coarse drives on cloudml use the respective coarse rests on cloudml3. No fallback to another step or older reference occurs for a stretched run. A mismatched marker fails closed.

Run sh replay.sh for local use only. Both entry points check the frozen protocol, simulation code and R1080 forecast. validation.log records local checks. main.csv contains R36 with a width-45 derivative, all.csv also checks R28 and R42 and R36 derivative widths 21 and 65. The phase projection always samples the tracked R36 center. In aperture controls only overlap phase and inferred motion vary. Each scale-1 row is a real R947 archive replay, each scale-2 row requires finished R1082 data. No predictions are used as substitute observations.

## Independent checks

The 960-frame horizon uses the R860/R863 isolation through 1080. Tracked k2 overlap rebuilt from saved vectors must agree with the text stream to 10⁻⁸ radians. Baseline gains and the weak, joint and unexpanded paths reproduce R1079 R36 archive scores to 10⁻⁵ μtime. Age offsets below are in millionths of a simulation time unit.

| R947 | Corrected gain | Full excess | First excess | Second excess | Weak unit path | R1081 upper path |
|---|---:|---:|---:|---:|---:|---:|
| W | 10746.376 | −200.170 | −72.289 | −127.881 | 10730.345 | 10727.626 |
| M | 10860.955 | −85.591 | −143.814 | +58.223 | 10878.269 | 10874.188 |
| P | 10855.962 | −90.584 | −67.387 | −23.197 | 10881.162 | 10876.722 |

A local temporary copy of the M archive exercised the pair installation and validation logic. Wrong length and wrong timestep were rejected. A separate synthetic stationary carrier reused as drive and matched rest at horizons 1920 and 1940 gives zero phase gain. Its position channel used the independently frozen predicted displacement to exercise the path code at nonzero speed. This synthetic control never enters either CSV. Gate tests include exact boundary failures at 100 and 30.

## Definitions for live scoring

* The first half ends at 900. The second ends at each integer T from 1760 through 1920, averaged. The full R1067 free-plane ceiling doubles to 21893.091905 μtime. The scalar rate uses ε=.008. The midpoint and late clearance hypotheses are checked for each observed pair. minimaxHalf is the least maximum excess over both halves and all late endpoints, floored at zero and restricted to amplitude coefficient ∈[−1,1]. A zero only satisfies these necessary conditions.
* fixed is projected age gain plus .046H at matched isolated phase. The full and second columns are the corrected excesses. pred columns read R1080 frozen arrays and err columns subtract these from observations. Every forecast is checked against scale.log at both durations. Forecasts for doubled M and P are full +191.714 and +240.691, second +367.011 and +296.603.
* unit is the R1065 weak integral B+K. joint uses qB+kK with q,k calibrated on R945/R947 at dt=.02, kept fixed even for dt=.01. This explains the exact in-sample coincidence with the R947 corrected gains. exact integrates the full conformal expression with a filtered numerical derivative. cost integrates half the squared difference between measured and ideal weak velocity. loss is ceiling minus weak unit path. The printed improvement in fractional velocity cost is twice the R947 cost divided by the R1082 cost.
* pathUpper sums the R1081 variational age bounds between successive demodulated positions. pathBracket measures the cumulative trial allowance. pathSup lower-bounds the necessary uniform change to the readout if those positions are imposed. The actual phase sensor follows the instantaneous center, so this is a conditional diagnostic. exact can slightly exceed pathUpper because derivative filtering does not preserve every specified displacement.
* Coarse M and P both need full >100 and second >200. For the protocol’s M step-change check the scorer reports full and second separately and conservatively requires both absolute changes <30. It reports W independently. Missing comparisons are marked pending. The fine M rest and drive are used together to avoid mistaking timestep-dependent free-clock drift for an excursion signal.

The bounds assume the analytic uniform incident field. The tests cannot establish a universal law at larger dilation, or distinguish all possible receiver and self-field effects.

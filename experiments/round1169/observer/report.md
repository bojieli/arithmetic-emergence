# One observer can track two simulated clocks within 500 ppm in four tests

We asked how much advance knowledge a detector needs to read two independent waves. In [R1166](../../round1166/shared/report.md), we combined two separately determined paths. Here a single controller decides where to go next using measurements available by the time of its decision. In a second test the observer estimates its initial speed from four phase readings for each wave. It no longer needs the two masses for steering.

| Nominal speed | Grid spacing | Peak pair gap using masses | Peak pair gap using phases | Peak individual error using phases |
|---|---:|---:|---:|---:|
| .3 | .5 | 161.62 | 169.57 | 172.40 |
| .3 | 2/3 | 155.48 | 163.38 | 166.03 |
| .5 | .5 | 460.36 | 481.95 | 492.28 |
| .5 | 2/3 | 409.82 | 431.13 | 441.71 |

All errors are parts per million. Each cell summarizes every eligible overlapping pair of integer endpoints from 2000 to 7986 with at least 1000 units of polygonal path age. The simulation step is .05. The largest discrepancy at half speed and spacing .5 arose on 2396–3635. The full span gave only 93.52 ppm. Lengthening the minimum duration to 3000 lowered the peak to 217.23 ppm. Known-mass study (`test.log`) · Phase study (`blind.log`).

## Procedure

L and W are the lower and higher frequency width-70 waves in separate simulations, both measured at transverse radius 10. Calibrate each phase against a corresponding measurement on an independently evolved stationary preparation. Use a monotone cubic interpolator from accumulated rest phase to rest path age. Compare the inferred durations between the two clocks and against the proper duration of the common path, summing √(1−Δx²) for each unit step. The latter is the scoring standard. No target errors enter steering.

Hold the detector still until t=2. In the [first experiment](protocol.md) use each phase gradient k and mass m to estimate speed k/√(m²+k²). In the [second](blind.md), estimate k from the phases at ±h at t=1 and frequency ω from the phases at the origin at t=0 and 2. Use the mean of the two k/ω estimates. At h=.5 the individual estimates are .499633 and .499722. The actual speeds are used to index the stored spatial arrays and evaluate results. The controller requires the measurement coordinates, spacing and timing. It still assumes the carrier dispersion approximation in using k/ω as speed. It does not derive that relation.

At event i average two tapered intensity centroid displacements, each about the same observer position at i−480. The taper is flat through 120 and falls to zero at 160. Use the R1143 gains and .65 speed limit. We store sufficient sums at nearby grid centers and interpolate with four points, ensuring access only to measurements within 160+2h of the earlier position. At unit signal speed the smallest steering time margin exceeded 76.8 and the smallest margin to acquire eight phase interpolation samples with delay 14 exceeded 4.2. All phase increments were between 0 and π. Measured amplitudes after 2000 exceeded 5% of launch. Linear interpolation changed pair peaks by less than .0001 ppm. Replaying each single-input controller recovered the earlier paths within .000003 units.

The [original phase script](first.py) attempted to access the launch location at late times outside the moving data window. An assertion stopped it. The corrected version reads just the requested initial three time levels at exact grid nodes.

## How much error can the launch tolerate?

The sensitivity check (`precision.log`) adds a deterministic bias to the initial moving speed. At h=.5 a bias of −.0001 left W at 499.38 ppm, while −.0002 gave 506.63 ppm. At −.0005 both W and the pair failed. Applying the same bias to the stationary test did not restore agreement. At spacing 2/3 a bias of −.0005 still passed. The threshold depends on resolution and the sign of the error.

If each of the four launch phases is perturbed by at most δ without changing the branch, the speed error is bounded by δ(1/h+|k/ω|)/(ω−δ). This follows by bounding numerator and denominator errors separately. At δ=.00001 radians the mean speed error bound is .0000422 for spacing .5 and .0000337 for 2/3. This bound (`bound.log`) concerns only the velocity input. A finite bias scan gives no uniform guarantee between samples. All subsequent data were treated as exact.

These are delayed observations of independent field records under a shared sampling rule. They assume synchronized arrays, access to two signals, a stationary reference and a preexisting clock for scheduling measurements. They do not establish a physically assembled clock, universal time dilation, or time emerging without an external parameter.

Run `sh replay.sh` using the archived arrays and the R408 Python environment. [Extraction](fetch.sh) uses the remote simulation arrays only if regeneration is needed. [Next predictions](holdout.md).

## Follow-up analysis

The [holdout catalog](catalog.py) lists each resolution and speed with its remote and local record names. In this directory use the R408 Python interpreter to run `verify.py` to reproduce the h=.5, v=.5 phase, mass and straight-path comparisons with the unified analysis. Run `ready.py midfast midslow finefast fineslow extra newhalf newmid` to collect only records with local phase references and score complete cases. The last two use the new speed. The other five also give independent-path predictions from R1166 via paired.py.

The first half-step pair available was the stationary and speed-.3 W record at h=2/3. With the higher frequency wave acting alone, its straight, mass-steered and phase-steered peaks were 419.14, 133.93 and 136.36 ppm. Single inputs (`slow-single.log`) via `single.py 1161-rest 1161-axial`. The second wave is required for the shared-path comparison.

## Paired clocks with a smaller time step

At h=2/3 and dt=.025 the phase-only speed initialization gave peak pair discrepancies of 161.75 ppm at .3 (`midslow-holdout.log`) and 423.57 ppm at .5 (`midfast-holdout.log`). Individual W maxima were 162.24 and 424.16 ppm. These repeat both decisions at the original .05 step. At half speed the straight-path pair still exceeded 500 ppm on 45,541 intervals. The numerical contrast between paths survives this time refinement. The records are from independent simulations with relativistically prepared initial motion.

At h=.5 and dt=.025 the same detector gave 167.87 ppm at .3 (`fineslow-holdout.log`) and 474.36 ppm at .5 (`finefast-holdout.log`), with individual W peaks of 168.45 and 475.15 ppm respectively. These confirm all four primary pass decisions across the two spatial spacings at the smaller step. The .5 case remains close to the threshold. These checks use the existing prepared waves.

## Held-out speed .4

The first new speed test (`newmid-holdout.log`) at h=2/3 and dt=.05 met the [forecast](holdout.md). With a single detector initialized from the phases, the largest absolute discrepancies were 15.39 ppm for L, 291.87 for W and 286.61 for W minus L. The latter fell to 128.47 for spans of at least 3000. All 11,985,029 eligible intervals passed the 500 ppm criterion. They overlap extensively. The straight reference gave 829.67 ppm at worst and exceeded the criterion on 9,315 intervals. Detector placement matters even for prepared motion. These results test the reading procedure and prepared clocks jointly.

The additional intermediate spacing (`extra-holdout.log`) h=10/13 at speed .5 and dt=.025 gave a pair maximum of 400.48 ppm, with L and W maxima 11.76 and 401.54. The 500 ppm criterion holds on this grid too.

The fine held-out speed (`newhalf-holdout.log`) h=.5 at speed .4 confirmed the prediction. Peak absolute L, W and pair errors were 15.43, 310.56 and 304.91 ppm. The pair maximum occurred on 2264–3433, exactly as on the coarser grid. For durations ≥3000 it was 135.97 ppm. On the straight path the peak was 858.30 ppm and 10,990 of 11,982,960 eligible overlapping intervals exceeded 500 ppm. Both grids consequently give the same answer for each observation method. The intermediate spacing result above belongs to the smaller time step at speed .5.

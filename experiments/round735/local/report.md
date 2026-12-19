# R735 · Does a moving clock require a global centroid?

**The balanced medium agrees with finite-packet theory using local detections.** The numerical clock ratio depends on how motion is read out. A stationary detector array gave a pair difference of .00306 on the faster pair, versus .000165 for the original global centroid and .000031 for a moving local peak. A detector-independent claim at the .0001 level would overstate this evidence.

## Local measurements

The [protocol](protocol.md) and [readouts](read.py) were fixed before scoring local estimates on the same R729 records. Each tap contains the projection onto a known internal rotating mode at one spatial location. The R729 experiment supplies calibrated position, time and a common internal phase convention. The positive rotating branch is selected with the same 31-frame filter, requiring 15 future frames for a centered value. This is a delayed measurement.

1. **Stationary gates.** Place 18 instruments from x=9.60 through 20.48 in increments of .64. Each uses only its own time series, finds an interior temporal peak of filtered intensity and applies three-point quadratic interpolation to intensity and the complex field. It reports just peak time and phase. Require ordered times and unwrap along successive reports, assuming less than π phase advance in magnitude between neighbors. Estimate speed and phase rate from endpoint increments. The reference is a resting packet at its origin, read over the original R729 time window. This method needs synchronized timestamps and a phase convention between receivers. It needs no simultaneous field map.
2. **Local peak tracking.** Start at the preparation center and search up to 20 neighboring taps by successive intensity comparisons on the first filtered frame. At each frame fit log intensity against position at seven adjacent taps centered near the last peak. Interpolate the complex field quadratically at the inferred maximum. Reject nonconcave fits or any trajectory requiring the two-tap step clamp. Estimate velocity and angular rate over frames 16–64. This technique requires local spatial access and stored time histories near the track.
3. **Global centroid.** Repeat the unchanged [R729](../../round729/matched/report.md) measurement as reference.

The continuum comparison evolves each initial complex Gaussian in Fourier space at ω(q)=sqrt(m²+c²q²) and c=.7127681898. The time evolution factor is cos(ωt)+i(.55/ω) sin(ωt). Use the *same measurement* on these analytic packets and on archived nonlinear trajectories. A moving packet's spatial peak, its intensity centroid and the times of maximum intensity at fixed stations need not follow the same path. A changing peak height alone can move the stationary event away from the instant of spatial peak passage.

## Frozen results

Each entry gives the number satisfying both absolute speed and angular rate errors below .005 relative to the corresponding analytic detector. Maxima use valid measurements only. Two windings and two species are tested per numerical setting, with both time steps at h=.004 and .008 except XY.

| Medium and mesh | Stationary gate passes | Max speed / rate error | Moving peak passes | Max speed / rate error |
|---|---:|---:|---:|---:|
| Balanced .016 | 3/4 | .01325 / .00991 | 4/4 | .00142 / .00119 |
| Balanced .008 | 6/8 | .00823 / .00545 | 8/8 | .00083 / .00076 |
| Balanced .004 | 8/8 | .00119 / .00124 | 8/8 | .00023 / .00014 |
| Uniform .004 | 8/8 | .000001 / .000001 | 8/8 | .000001 / .000001 |
| XY .008 | 0/4 | .02569 / .00456 | 1/4 | .03055 / .01656 |

For XY two gate series peaked at the observation edge and one tracker clamped. Removing the branch filter left two of four gate series with edge or ordering failures and two moving trackers clamped in the finest balanced, smaller-step set alone. Both methods depend on isolating the chosen rotating branch. An unwrapped phase increment below π by itself is not proof against an extra hidden turn. See scores (`scores.csv`) and summaries (`results.txt`).

At h=.004, dt=.001, the faster matched pair illustrates the difference. Species are ordered by increasing internal mass.

| Measurement | Speeds | Moving/rest ratios | Analytic ratios |
|---|---|---|---|
| Global centroid | .533718, .533682 | .660106, .660271 | .660076, .660227 |
| Moving peak | .532809, .532859 | .661528, .661559 | .661783, .661898 |
| Stationary gates | .533293, .533261 | .658030, .661090 | .661452, .661686 |

At the lower winding, the corresponding observed pair differences are .000371, .000170 and .001600. Even in analytic packets the lower-winding gate pair differs by .001720. Because the readout changes the phase events and sometimes the observation window, an apparent pair splitting cannot by itself establish different limiting speeds.

## Sensitivity and single-instrument limits

A [post hoc check](gate_check.md) fits each local log intensity over up to eleven time samples and the local unwrapped phase with a cubic. Taking slopes across the 18 event reports then gives 20/20 balanced passes, with worst errors .000293 and .000157 at h=.004. XY still passes 0/4. Refining the analytic gate spacing from .64 to .16 reduces the maximum reported phase step below .176 radians, leaving endpoint estimates unchanged to 10⁻⁹. This is an alias check in the analytic model. Timing a broad maximum remains sensitive to perturbations near the peak. Checks (`gate_check.txt`)

A [single fixed tap](single.md) at x=15.36 avoids station synchronization but measures a laboratory frequency. Assuming plane dispersion permits the estimates m/ω and c sqrt(1−(m/ω)²) for clock ratio and speed magnitude. Against independently measured centroids at h=.004, maximum errors were .00496 and .00796, respectively. Subtracting the biases predicted from known analytic packets reduced them to .000060 and .000025. XY at h=.008 still misses by .04733 and .03194. This inference uses the mass, dispersion relation and prepared waveform. It cannot independently establish those inputs. Single-tap results (`single.txt`)

## Scope

These are retrospective CPU analyses of existing 1D trajectories with imposed static stiffness mixing, known internal projection, supplied apparatus and calibrated space and time. No additional GPU runs or new physical holdouts were used. No one-pixel, self-timed measurement of universal proper time follows. Run `sh replay.sh` here with the existing R729 projections and project NumPy interpreter. PYTHON overrides the interpreter.

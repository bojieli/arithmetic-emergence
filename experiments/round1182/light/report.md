# R1182 | Changing only the launch rotation rate

The corrected temporal polarization eliminates the early centroid reversals of the light packet. **Its timing gets worse on every registered detector.** The straight observer's worst interval changes from +1146.82 ppm under [R1174](../../round1174/light/report.md) to −6263.67 ppm. Every one of the 3,501,981 straight intervals of duration ≥3000 fails 500 ppm.

## Light packet

Set Ω=√(m²+k²) with k=m/2. The only change in the solver (`init.diff`) multiplies the initial sine contribution to velocity by √1.25. The spherical Gaussian width W=70, amplitude, phase profile, zero envelope advection and geometry are unchanged. This changes the energy and current. The discrete launch energy rises from 15.74848 to 17.49693. The [protocol](protocol.md) uses h=2/3 dt=.05 and the R1159 stationary reference.

|Observer|Worst ≥1000 ppm|Events|Worst ≥3000 ppm|Whole ppm|
|---|---:|---:|---:|---:|
|Straight|−6263.67|6162–7281|−3766.91|−2729.24|
|Direct centroid|−6255.16|6164–7283|−3767.38|−2726.49|
|Delayed|−6255.64|6163–7282|−3767.86|−2732.35|

The nominal matched slope is −3086.73 ppm. The delayed path allows delivery 14 samples after each event, ending at 7986. The straight path fails 11,827,404 of 11,919,403 intervals of duration ≥1000. Replacing eight with twelve axial interpolation sites changes each peak by less than .000001 ppm. The direct centroid's maximum step falls from 3.453 to .874 and all three observers now have admissible speeds, amplitude and phase steps. The centroid fit gives .4476784 and delayed fit .4475974 compared with the free estimate .4472136. Observers (`k1-receivers.csv`) · Timing (`nominal.log`)

Late median E100 is .79602 of launch. All 21 sampled currents exceed threshold and the median relative k2 amplitude is .03011. The minimum scored amplitude of the straight signal is 2.159 times launch. The disagreement survives despite those separate measures of signal quality.

An independent [angular shape calculation](../../round1189/anisotropy/report.md) forecast −6261.26 ppm on the same pair before seeing this moving solution. Correct temporal polarization raises forward intensity without removing the broader intrinsic envelope. A nonlinear resting surrogate with the broader axial width accounts for much of the observed timing shift.

## Verification

The ten-channel launch and energy audit (`axial.audit`) checks every axial site in the recording window at launch. Sensor replay error is below 4×10⁻¹⁵. Energy agrees to 1.08×10⁻¹² relative. A prefix check (`verified.log`) verifies all three 8-site rate extrema independently. Run bash replay.sh. The cloudml2 launch used GPU4 after a fresh idle check. The full 630,315,296-byte output remains at /dev/shm/r1182/axial.bin.

## Heavy packet, independent reader

The nominal observer loses the heavy signal. Its minimum relative amplitude .0344 falls below .05, even though the phase advances at each sample. The direct centroid and delayed observations (`k2-receivers.csv`) both pass the signal and speed cuts. They give worst discrepancies +6793.22 ppm on 3811–4963 and +24493.66 ppm on 6816–7937, with whole-span +1974.81 and +5148.68 ppm. The worst errors remain +3983.09 and +10103.83 ppm for durations ≥3000. The stronger launch rotation does restore admissible tracking of the heavy packet, but it leaves a large timing error.

The independent prefix test (`verified2.log`) checks both admissible extrema. The tracked offsets exceed the saved ±24 local window, so expanded sampling (`expanded.log`) returns to the full file on cloudml. Both eight- and twelve-site sampling give the same admissibility decisions. The absolute complex signal differences are below 2.4×10⁻⁸. Run bash heavy.sh for the archived local replay and bash expanded.sh for that additional remote test. The heavy evolution came from the [parallel lane](../heavy).

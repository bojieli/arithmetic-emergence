# R1174 | Motion from a phase gradient alone

The light W70 packet moves and retains .80851 of its initial energy inside radius 100 at late times. Every one of 21 sampled currents is positive and above threshold. **It fails the 500 ppm timing test**, even with delayed tracking. A phase gradient alone produced motion, but did not yield the same timing performance as the contracted R1159 controls. This is a single discretization and two different preparation classes.

## Light clock

The [launch](protocol.md) uses only a new initial axial phase kz, k=m/2. The rate of rotation remains m. No change to the envelope or its velocity is introduced. The nominal v=1/√5 enters recording only. Only initialization differs from R1159 (`init.diff`). The stationary reference is the R1159 rest record. The graph mode k1 is sampled at transverse radius ten. The nominal observer and the [delayed receiver](detectors.md) use the inverse of their respective stationary phase histories. The latter reads through event 7986 so the last measurement can be delivered within 8000.

|Path|Worst ≥1000 ppm|Worst ≥3000 ppm|Whole ppm|Violations ≥1000|
|---|---:|---:|---:|---:|
|Nominal|+1146.82|+509.41|+102.40|939,736 of 11,919,403|
|Delayed|+1143.82|+507.39|+98.80|911,911 of 11,851,146|

The limiting intervals are 6465–7584 and 6467–7586. Switching from eight to twelve interpolation sites changes the peaks by less than .000002 ppm. Both paths satisfy the amplitude, step and velocity tests. The nominal minimum scored amplitude is 1.221 times launch. Its late median relative k2 amplitude is .02172. The matched slope error is +298.82 ppm, which understates the interval failures. A direct centroid fit gives speed .4476023, a delayed path fit .4475171, compared to .4472136 predicted for the free central wave. Receiver details (`k1-receivers.csv`) · Nominal (`nominal.log`)

The instantaneous intensity centroid fails the timelike condition on 145 steps between events 9 and 266, reaching 3.453. Its phase runs backward on 36 early steps. A centroid can move rapidly as different parts of the field brighten and dim. This is not a physical trajectory for the full experiment. Over 2000…8000 only, all centroid steps are timelike. Its diagnostic peak there is still +1144.06 ppm.

## Heavy packet on the same detector rules

The [heavy run](../heavy/protocol.md) uses k2. Its stationary reference is R1148. None of the three observers passes all validity tests. The nominal detector has a single amplitude dip at 7686 down to .04663 of launch and one reversed phase step. The delayed observer drops to .02151 at 4522, followed by a −1.87047 radian step. These failures persist using twelve sites. The centroid has 150 superluminal apparent steps between events 9 and 242 and 44 reversed phase steps. Its late fit speed is .4495921, compared to .4489097 for the delayed path. Minima and timing (`diagnostic2.log`) · Independent wider interpolation (`expanded.log`)

A diagnostic calculation keeps the signed phase increments through reversals and compares elapsed durations only within 2000…8000, when even the centroid is timelike. No early centroid trajectory duration enters the scored differences. The maximum discrepancies are +49,504 ppm nominal, +21,043 ppm delayed, and +20,440 ppm centroid. Every qualifying pair on each path fails 500 ppm. In particular, from 2000 onward the direct centroid has amplitude at least 3.40 of launch and steps at least .498 radians. The single local amplitude dips seen on the other paths cannot alone explain the sustained heavy drift. These comparisons do not restore the inadmissible trajectories.

## Reproduction

Raw audit (`axial.audit`) verifies the initial 721-site, ten-channel signal, energy within 7×10⁻¹³ relative, sensor and aperture. The raw light record remains in /dev/shm/r1174/axial.bin on cloudml2. Run bash replay.sh for local checks. An invalid square-root warning is expected for the early non-timelike direct centroid before rejection. The [diagnostic calculation](diagnostic.py) checks timelikeness on the scored range independently. The heavy 12-site remote check can be repeated with bash expanded.sh while the heavy raw file is available.

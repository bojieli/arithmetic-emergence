# R1194 | A contracted light clock passes without envelope advection

**All three paths passed the 500 ppm timing test.** Removing the initial envelope velocity from [R1185](../../round1185/light/report.md) reduced the nominal peak from 36.43 to 22.93 ppm. My [prediction](protocol.md) that this peak would increase failed. The expected larger early oscillations of the centroid speed and sustained localization were observed.

## Controlled launch

The only solver change (`init.diff`) deletes v z/Wz² times the Gaussian displacement from its initial velocity. Retain k=m/2, v=1/√5, γ=√1.25, angular rate γm, peak .009208151015845567, transverse W=70, axial Wz=70/γ and positive k1 rotation. Keep R4800, z=±6000, h=2/3, dt=.05, T8000. The initial amplitude envelope has zero time derivative. The traveling phase still supplies axial momentum. This preparation requires a prescribed phase and contracted width.

Compare with the original [stationary reference](../../round1159/space) at transverse radius ten using [R1174 detector rules](../../round1174/light/detectors.md). Invert phase on each path’s matching rest calibration. Score integer pairs from 2000 to 8000 spanning ≥1000 or ≥3000 proper time units, with the delayed endpoint at 7986 to allow delivery. Rates below are signed ppm and peak selects the largest absolute rate error.

| Observer | Peak ≥1000 | Peak interval | Peak ≥3000 | Whole | Violations ≥1000 |
|---|---:|---|---:|---:|---:|
| Nominal | +22.927 | 5659–6782 | +11.485 | +4.733 | 0 / 11,919,403 |
| Direct centroid | +18.202 | 5097–6224 | +10.744 | +7.346 | 0 / 11,919,403 |
| Delayed | +17.929 | 5097–6224 | +10.521 | +7.873 | 0 / 11,851,146 |

Receiver rows (`k1-receivers.csv`) show timelike paths, strictly increasing phases with steps below π and minimum scored amplitudes above 1.29 times launch. Late median E100 fraction was .82435. All 21 current samples passed. Late median k2/k1 magnitude was .02331. The nominal matched regression (`nominal.log`) gave +7.276 ppm. Direct and delayed speed fits were .447628 and .447590.

## What changed

The paired comparison (`contrast.log`) shows that the direct centroid’s first unit step fell from .44741 to .06175. Its step standard deviation over the first 480 increments rose from .01041 to .11241. The maximum speed reached .87331. Over the scored period the standard deviations were nearly identical at .000467. Removing advection has a large effect on early centroid motion without causing a comparable late timing failure.

Subtract each path’s polygonal age from its indicated age, then subtract the corresponding R1185 residual at the same lab endpoints. Dividing this change by common nominal proper duration gives maximum signed changes of +19.75 ppm nominal, −6.66 direct and −6.67 delayed across intervals spanning at least 1000 nominal units. These are paired comparisons, distinct from subtracting separately maximized errors.

At fixed peak, rotation, phase and zero envelope advection, [R1182](../../round1182/light/protocol.md) differs here in the axial width. Contracting the width from 70 to 70/γ changes its nominal peak (`../../round1182/light/k1-receivers.csv`) from −6263.67 to +22.93 ppm. This change also alters integrated current, energy, and spectral width. The [R1187 amplitude-only adjustment](../../round1187/light/report.md) came closer to the original rest invariant energy but gave +1391.10 ppm. The continuum integral (`invariant.csv`) gives √(E²−P²)/Erest of 1.000073679 here and .999999991 in R1185. Both have unit initial integrated rotating current relative to rest. These controls identify an effective preparation for this carrier. They do not establish that contraction is necessary for other shapes or that the field selects its own contraction.

## Verification and replay

The single run used cloudml2 device 0 after preflight (`launch.log`). Raw data remain at /dev/shm/r1194/axial.bin. The raw audit (`axial.audit`) verified the initial ten-channel trace within 10⁻¹⁷ and launch energy within 6×10⁻¹³ relative. The interpolated coefficients and E100 agree with independent calculations within 3.3×10⁻¹⁵ and 1.4×10⁻¹³ absolute. Increasing interpolation support from eight to twelve sites changed all three peaks by less than .000001 ppm. The independent extrema check (`verified.log`) passed all three rows. There is only one resolution.

Run `bash replay.sh` in this directory, then use the same Python environment to run contrast.py and invariant.py for the supplemental comparisons. The rest readings link to the original R1174 archive.

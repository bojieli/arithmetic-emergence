# R1195 · Advection alone leaves the wide clock far outside tolerance

At the same peak, phase gradient and central rotation rate, the **uncontracted, advected launch fails every nominal timing window**. The error profile is much closer to R1182 without advection than to the contracted, advected R1185 control. It retains comparable energy in a moving aperture. This result concerns the nominal detector in a finite axisymmetric simulation.

| Preparation | Initial energy | Late E100 % | Matched slope ppm | Whole inverse ppm | Worst ≥1000 ppm | Worst ≥3000 ppm |
|---|---:|---:|---:|---:|---:|---:|
| [R1182](../../round1182/heavy/report.md) spherical | 45.78678 | 64.50 | +49280 | +46862 | +89167 | +67411 |
| R1195 spherical and advected | 45.78760 | 64.47 | +49284 | +46925 | +89248 | +67555 |
| [R1185](../../round1185/heavy/report.md) contracted and advected | 40.95478 | 61.17 | +52 | +.35 | +1076 | +375 |

R1195 differs from R1185 by a single source change. The axial width squared is W²=4900 in both the Gaussian and its derivative, in place of W²(1−v²)=3920. The advective term is vzF cos θ/W². The common launch has speed parameter 1/√5, graph mode 2, θ=4πy/5+π/7+m₂z/2, temporal rate √1.25 m₂, W=70 and peak .009208151015845567. Relative to R1182 the additional advective derivative raises initial grid energy by 18.05 ppm. Relative to R1185, changing width also changes the gradient, integrated energy and action. These three cases do not isolate shape at fixed energy, or the effect of omitting advection from an already contracted launch.

## Timing and signal

The [registered](protocol.md) positive retention and negative timing predictions both hold. All 11,919,403 overlapping endpoint pairs on 2000…8000 spanning at least 1000 nominal proper units exceed +500 ppm. The minimum error is +1573 ppm and the worst +89247.88 ppm on 5625–6744. The maximum for the 3000 cut is +67554.66 ppm on 4628–7983. The reference is R1148 at rest, measured at radius ten, with a monotone cubic inverse to estimate elapsed age from moving phase. The nominal detector reads at z=t/√5.

These rates are diagnostic only. The moving signal reverses on 4055–4056 and 6551–6552, and spends eight readings below .05 times launch during 6548–6555. Its minimum relative amplitude is .01144. Although all 21 scheduled positive chirality checks pass, 16 unit-cadence currents are nonpositive. The fixed-position current and phase difference along a moving path probe different aspects of the field.

An additional signed comparison in paired.log (`paired.log`) uses identical endpoint pairs across the three runs. R1195 minus R1182 differs by 95.40 ppm RMS and a maximum 3189.84 ppm on 5434–6553, near the amplitude dip. R1195 minus R1185 differs by 53002.99 ppm RMS and up to 89127.71 ppm. Thus advection affects individual intervals even though it changes the broad error profile relatively little. For 5000–8000 alone all 1,771,903 windows fail in both spherical launches. R1185 passes all of these later windows.

## Motion, audits and replay

The intensity centroid moves at .45064 and the E150 centroid at .44982. Their respective final offsets from the nominal prediction are +18.58 and +20.34. The mode peak stays inside the sensor bank. R1195 E100 late medians are 64.47% at exact position, 64.45% at the nearest node and 65.68% with the center optimized separately.

The unchanged solver uses h=2/3, dt=.05, R4800 and ±7000 axial walls through T8000. Preflight and source hashes are in launch.log. The independent audit (`plan.audit`) checks the complex launch profile along the sensor array to 2.6×10⁻¹⁷, the recorded detector interpolation to 4.2×10⁻¹⁵ and E100 to 4.2×10⁻¹³. The separate discrete energy sum agrees within 4.1×10⁻¹¹ absolute. The full raw sensor and energy archive is cloudml /dev/shm/r1195/heavy.bin, matching the recorded SHA256 at analysis time. Run bash replay.sh to verify compact records and reproduce measurements. No additional GPU launches were used for this comparison.

# R1185 · A contracted clock cancels its full-run error

**The full inverse comparison gives +0.353 ppm. The same clock exceeds +1075 ppm on a shorter interval.** The contracted Gaussian passes the signal and energy checks, yet fails the 500 ppm interval rule. Every interval of at least 3000 nominal proper units passes.

## Controlled preparation

The [protocol](protocol.md) uses the [R1171](../../round1171/holdout/protocol.md) k=2 solver unchanged, W=70, phase π/7, positive chirality, v=1/√5, h=2/3, dt=.05, R4800, axial half-length 7000. Set γ=√1.25, m²=(1−cos(4π/5))/4. At launch, write

    θ = 4πy/5 + π/7 + mz/2
    F = A exp[−(ρ²+γ²z²)/(2W²)],  A = .009208151015845567
    X−1 = F cos θ
    X_t = F [γm sin θ + v γ²z cos θ / W²].

All arms have the same peak, transverse shape and spatial phase. [R1174](../../round1174/heavy/protocol.md) uses spherical width and m as the sine coefficient, with no advection. [R1182](../../round1182/heavy/protocol.md) changes that rate to γm. This arm also contracts the longitudinal width and includes envelope advection. It implements the rigid moving ansatz. A Lorentz transform of the evolving nonlinear rest history would require additional fields as in [R1115](../../round1115/cauchy/report.md). The two changes in this arm are coupled, and their individual effects are unidentified.

## Nominal sensor and timing

At ρ=10, z=vt read negative unwrapped q₂ phase with launch phase removed. Invert it through the [R1148 stationary](../../round1148/space/report.md) phase using monotone piecewise cubic interpolation. The reference uses the same law and spacing with half-length 6000. All detectors have a continuum travel margin to the remote walls over 0–8000. Compare age increments to Δt/γ over every integer pair in 2000–8000 spanning at least 1000 nominal proper units. The overlapping windows are deterministic comparisons. Lab slopes compare the same lab range after the γ factor, while matched slopes interpolate the reference at t/γ.

| Arm | Lab ppm | Matched ppm | Whole inverse ppm | Worst ≥1000 ppm | Minimum relative amplitude |
|---|---:|---:|---:|---:|---:|
| Spatial phase alone | +20091.98 | +19117.93 | +22666.17 | 49503.67 | .0466 |
| Rate adjusted | +50282.94 | +49280.05 | +46862.07 | 89166.69 | .0344 |
| Contracted, advected | +1007.98 | +52.14 | +.353 | 1075.85 | 1.9057 |

Full results (`results.log`). The first two inversions are diagnostics because both miss the .05 amplitude criterion and the original arm also has a phase reversal. The contracted launch passes every signal check. Adjacent phase advances lie in [.42035,.60212] rad. There are no nonpositive current readings. All 21 late current checks exceed .1. The minimum signed interval error is −484.02 ppm. All 26,629 failures out of 11,919,403 intervals are positive. The largest is at 2317–3485. Raising the minimum duration to 3000 gives a maximum of +374.64 at 2317–5967 and zero failures in 3,501,981 comparisons.

The age decomposition (`timing.log`) explains the unusually small full result. Rest-calibrated age minus t/γ is +.144731 at 2000, −.909817 at 2317, +.214114 at 3485 and +.146626 at 8000. The three successive changes −1.05455, +1.12393 and −.06749 sum to +.001895. The first segment is shorter than the 1000-unit threshold. The net increment hides a large signed excursion and leaves an absolute endpoint offset of .146626.

## Kinematics and verification

The intensity and E150 centroid speeds are .447067 and .447153 against nominal .447214, with maximum offsets 5.626 and 4.575 over the scoring window. There are no detector edge hits. Exact-centered late E100 is .61165 of launch, compared with .61167 at the nearest node and .61321 at the energy-optimizing center. The nominal test does not correct the path or fit the expected speed.

Run `sh replay.sh` with NumPy and SciPy and all three neighboring compact archives. Raw verification (`plan.audit`) matches the analytic q₂ and velocity across all 721 initial samples within 2.16×10⁻¹⁷. Independent interpolation and E100 agree within 1.04×10⁻¹⁴ and 2×10⁻¹³ respectively. The separated discrete energy sum reproduces 40.95478430 within 10⁻¹² relative. A second pairwise phase accumulation and running-extrema search recovers the worst difference within 10⁻⁸ ppm. The original sensor bank remains on cloudml at `/dev/shm/r1185/heavy.bin`.

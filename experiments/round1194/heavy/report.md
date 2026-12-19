# R1194 · Envelope advection is a small correction to the contracted heavy clock

**Removing the initial envelope derivative lowers the largest nominal timing error from 1075.85 to 992.91 ppm, while the full-run error grows from .35 to 3.02 ppm.** The contracted clock retains a strong carrier and stays localized without this term. Both contracted preparations fail the 500 ppm rule on some intervals.

## Intervention

The [frozen protocol](protocol.md) preserved [R1185](../../round1185/heavy/report.md) including the launch peak, k=2 phase, contracted envelope, time rate, cylinder, velocity, spacing and detector. At v=1/√5, γ=√1.25, W=70 and W_z=W/γ, define

    θ = 4πy/5 + π/7 + mz/2
    F = A exp[−ρ²/(2W²)−z²/(2W_z²)]
    X−1 = F cos θ
    X_t = γm F sin θ.

The single edit (`edit.diff`) deletes Fvz cos θ/W_z² from the velocity. The first-harmonic-in-time launch rate is unchanged. This term changes the envelope's initial derivative and the kinetic energy. Rotation still carries spatial momentum through the phase gradient. The source check (`source.log`) verifies an otherwise identical solver and plan. Only this heavy arm was run.

The receiver at ρ=10, z=vt uses h=2/3, dt=.05, T=8000, R4800, half-length 7000, and the [R1148](../../round1148/space/report.md) stationary reference. Map negative unwrapped q₂ phase to rest age by monotone cubic interpolation. Test every integer pair in t=2000–8000 with nominal proper duration Δt/γ at least 1000. Matched slopes compare to the stationary phase at t/γ. All timing entries are ppm.

| Preparation | Matched | Whole inverse | Worst ≥1000 | Worst ≥3000 | Min relative amplitude |
|---|---:|---:|---:|---:|---:|
| Spherical, rate adjusted (`../../round1182/heavy/results.log`) | +49280.05 | +46862.07 | 89166.69 | 67410.72 | .0344 |
| Contracted, no advection | +48.41 | +3.02 | 992.91 | 340.59 | 2.0642 |
| Contracted, advected | +52.14 | +.35 | 1075.85 | 374.64 | 1.9057 |

Results (`results.log`). The spherical signal misses the .05 amplitude requirement, so its timing is diagnostic. The current arm has a +1004.25 ppm lab slope discrepancy and maximum +992.91 ppm on 2317–3484. Of 11,919,403 eligible intervals, 20,249 exceed +500 ppm and none falls below −500. The minimum signed value is −427.55 ppm. All 3,501,981 intervals of at least 3000 pass, with maximum +340.59 on 2317–5971.

## What the comparisons isolate

At zero advection, contracting the envelope changes the inferred rate of a single interval by as much as −89057.46 ppm and reduces launch energy by 10.56%. At fixed contracted width, restoring advection changes individual interval results by at most +91.15 ppm in magnitude and 12.61 ppm RMS. Energy increases by 22.56 ppm. See paired differences (`contrast.log`). These conditional comparisons identify contraction as the larger change in the measured sequence. The spherical arm has weak signal and the interventions change energy. They do not identify a universal shape law, separate energy from width, or determine the effect of adding advection at spherical width.

Endpoint analysis (`timing.log`) finds age offsets of +.12666 at 2000, −.85182 at 2317, +.18539 at 3485 and +.14289 at 8000. The early loss and gain nearly cancel. First and last readings alone miss this excursion. Late E100 centered exactly on the nominal path is .61170. Every late current sample passes, phase increments remain in [.42758,.60235] radians and no phase or current reversals (`diagnostics.log`) occur. Intensity and E150 centroid speeds are .446989 and .447077 versus nominal .447214.

## Reproduction

Run `sh replay.sh` here with NumPy, SciPy and the neighboring records. The raw audit (`plan.audit`) verifies all 721 initial complex q₂ and velocity samples to 2.16×10⁻¹⁷, nominal sensor interpolation to 1.05×10⁻¹⁴ and E100 to 3.20×10⁻¹³. The independent energy sum gives 40.95386052535 versus 40.95386052531 measured. Pairwise phase accumulation with a running-extrema search verifies the maximum within 6×10⁻⁹ ppm. The original data remain on cloudml at `/dev/shm/r1194/heavy.bin`.

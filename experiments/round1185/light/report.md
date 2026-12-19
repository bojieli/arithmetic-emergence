# R1185 | Matched light clock at speed 1/√5

**All three receivers passed 500 ppm on every eligible interval.** The fully prepared launch gave a nominal peak of 36.43 ppm, versus 1146.82 ppm for the phase-only launch and 6263.67 ppm in magnitude after correcting its central frequency alone. This makes the matched packet a positive control at the same speed, amplitude, mesh, observation times and calibration.

## Launch and measurement

Keep the [R1174](../../round1174/light/report.md) k1 parameters and use its original [transfer.cu](transfer.cu) with pad 3. At γ=√1.25 and v=1/√5, k=γmv=m/2. Use transverse Gaussian W=70, axial width W/γ, peak .009208151015845567. The displacement is this envelope times cos(2πj/5+kz). The velocity is the same envelope times γm sin(2πj/5+kz) plus v z/(W/γ)² times the displacement. The [frequency-only launch](../../round1182/light/protocol.md) has the same phase and γm but an isotropic envelope without axial advection. Motion here is an imposed initial condition.

Evolve the five-field quartic sector to 8000 on the radius-4800, axial ±6000 mesh at h=2/3, dt=.05. At transverse radius ten, infer time by inverting the matching [R1159](../../round1159/space) stationary phase. Use all integer pairs from 2000 to 8000 spanning ≥1000 or ≥3000 units of polygonal proper time. The [delayed path](../../round1174/light/detectors.md) ends at 7986 to allow delivery. Peaks maximize absolute error and retain its sign. All rate entries are ppm.

| Observer | Peak ≥1000 | Critical interval | Peak ≥3000 | Whole | Violations ≥1000 |
|---|---:|---|---:|---:|---:|
| Nominal | +36.430 | 5659–7188 | +17.414 | +2.604 | 0 / 11,919,403 |
| Direct centroid | +17.286 | 5098–6225 | +11.672 | +8.481 | 0 / 11,919,403 |
| Delayed | +17.060 | 5098–6225 | +11.493 | +9.098 | 0 / 11,851,146 |

The nominal (`nominal.log`) matched regression residual was +8.649 ppm. Late E100 retained .82426 of initial energy, versus .82475 for rest. All 21 current readings passed and the late median k2/k1 amplitude ratio was .02322. All paths stayed timelike and passed amplitude and phase checks. The direct and delayed fitted speeds were .447840 and .447817, above the nominal .447214. The packet timing can agree even when measured trajectories drift several spatial units. Rows (`k1-receivers.csv`) and fits (`k1-receivers.log`).

## Preparation and limits

The [linear launch calculation](polarization.py) projects each spectral mode of the initial Gaussian onto the two free frequency signs. At axial wave number p and transverse magnitude q, Ω²=m²+p²+q². With initial velocity −iC times complex displacement, the two energies are proportional to (Ω±C)². R1174 uses C=m, R1182 uses C=γm and R1185 uses C=γm+v(p−k). Integrating over the squared launch spectrum gives opposite-sign fractions (`polarization.log`) .003159, .00002375 and .000000209 respectively. The smaller opposite fraction in R1182 did not deliver better timing than R1174. The preparation changes integrated energy, current, and spatial structure together. This comparison cannot isolate one of them as the cause. It tests one mesh and the specified initial envelope. The contracted translating Gaussian is not an exact boost of the evolving nonlinear rest solution.

## Checks

[Protocol](protocol.md) and preflight (`launch.log`) preceded the single cloudml2 GPU 0 run. The raw audit (`axial.audit`) reproduced launch energy within 6×10⁻¹³ relative, all 721 initial detector sites and ten channels within 10⁻¹⁷ absolute, interpolated channels within 3.3×10⁻¹⁵ and E100 within 1.2×10⁻¹³. Independent extrema verification (`verified.log`) passed. Increasing interpolation from 8 to 12 nodes shifted peak errors by less than .000001 ppm. Raw data remain at /dev/shm/r1185/axial.bin. Run `bash replay.sh` locally and `../../round408/clocks/.venv/bin/python polarization.py` for the launch calculation.

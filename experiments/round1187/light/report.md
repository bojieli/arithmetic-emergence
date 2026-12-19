# R1187 | Matching the initial energy and current of the light packet

**The rescaled packet stayed localized, but all three receivers exceeded 500 ppm.** The nominal peak dropped in magnitude from 6264 ppm for [R1182](../../round1182/light/protocol.md) to 1391 ppm. The fully prepared [R1185](../../round1185/light/report.md) control reached only 36.43 ppm on that path. The two launches agree in initial integrated rotating current and within .34 ppm in the continuum invariant energy, while their spatial and velocity profiles still differ.

## One change to R1182

Reduce the amplitude of the k1 initial displacement and time derivative by 1/√γ = 1.25^(−1/4), leaving spherical width W=70, central wave number k=m/2 and sine velocity factor γm intact. The one-line change (`init.diff`) leaves envelope advection zero. Keep the radius-4800 cylinder with axial ±6000, h=2/3, dt=.05 through T8000. Calibrate the detector at radius ten using [R1159](../../round1159/space) stationary phase on the corresponding receiver path, with the original rest amplitude. The moving launch energy on this mesh is 15.64973034, or 1.1178324 times rest, within .019% of the predicted factor γ. The [protocol](protocol.md) energy and localization predictions passed. Its nominal timing prediction failed.

## Receiver results

Use all integer pairs in 2000…8000 separated by at least 1000 or 3000 path time units. The [delayed observer](../../round1174/light/detectors.md) ends at 7986. Rate differences in ppm retain the sign on the interval of largest magnitude.

| Path | Peak ≥1000 | Interval | Peak ≥3000 | Whole | Violations ≥1000 |
|---|---:|---|---:|---:|---:|
| Nominal | +1391.10 | 6473–7592 | +636.57 | +184.27 | 2,956,995 / 11,919,403 |
| Direct centroid | +1387.91 | 6475–7594 | +634.75 | +185.12 | 2,947,912 / 11,919,403 |
| Delayed | +1387.65 | 6475–7594 | +634.41 | +181.10 | 2,919,043 / 11,851,146 |

All paths remained timelike with positive phase steps below π and minimum scored amplitudes above 1.28 times their own launch values. The nominal (`nominal.log`) late median E100 fraction was .81001. All 21 sampled currents passed and the median late k2/k1 amplitude was .02154. The matched slope residual was +390.41 ppm. Fitted direct and delayed speeds were .447617 and .447532, compared with nominal .447214. Changing from eight interpolation sites to twelve moved every reported peak by less than .000001 ppm. Receiver rows (`k1-receivers.csv`) and independent check (`verified.log`).

## What the rescaling matches

For a peak a, transverse width W, axial width L, phase kz and velocity ω sin plus u z/L² times the cosine, let I = a² π^(3/2) W² L. Averaging over the five labels and integrating the Gaussian in continuum space gives the following initial data for the original quartic potential. Energy includes the second harmonic of the squared displacement.

    E = I [ω² + k² + m² + 1/W² + (1+u²)/(2L²)] / 4
        + I a² [1−cos(4π/5)] / (256 × 2^(3/2))
    Pz = I [ω k + u/(2L²)] / 2
    M = √(E²−Pz²)
    J ∝ I ω

The current J is the spatially integrated rotating-mode diagnostic at launch. No continuous charge conservation is assumed. The mass M here is the invariant of the entire launch, including any radiation. It need not equal the eventual core mass. The [calculation](invariant.py) uses infinite-domain continuum integrals, distinct from the independently verified finite-difference launch energy.

| Preparation | M / rest E | J / rest J | Pz/E | Nominal peak ppm |
|---|---:|---:|---:|---:|
| [R1174 phase only](../../round1174/light/report.md) | 1.007878466 | 1 | .44409371 | +1146.82 |
| R1182 central frequency | 1.118033901 | 1.118033989 | .44689594 | −6263.67 |
| R1187 rescaled | .999999663 | 1 | .44689603 | +1391.10 |
| R1185 contracted, advected | .999999991 | 1 | .44710714 | +36.43 |

The results exclude a simple rule that matching these two integrated launch quantities suffices for timing at the tested resolution. They leave several possible causes. The two matched launches have different axial widths, advection, peak amplitudes and momentum-to-energy ratios. Even the normalized linear frequency composition stays fixed under amplitude rescaling, yet timing changes strongly. The test has a single discretization, no exact boost of the evolving nonlinear rest packet and no evidence that any single remaining difference is decisive.

## Verification

Raw audit (`axial.audit`) found relative launch energy error below 7×10⁻¹³, ten-channel launch error below 10⁻¹⁷, maximal interpolation discrepancy below 3.3×10⁻¹⁵ and E100 error below 9×10⁻¹⁴ absolute. The first deployment stopped at directory creation because the heavy experiment occupied the round directory. After a fresh idle and memory check, the sole light run used cloudml2 GPU 1 under /dev/shm/r1187/light. The completed 630315296-byte file is also hardlinked at /dev/shm/r1187/axial.bin. The heavy files were left intact.

Run `bash replay.sh` for the local records and `../../round408/clocks/.venv/bin/python invariant.py` to regenerate the launch comparison (`invariant.csv`). The stationary receiver file links to R1174's R1159 calibration.

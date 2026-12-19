# Twenty-five residues restore the fast axial branch

On the 25-residue graph both charged harmonics reached 0.68 of the neutral speed. At ε = 1/8 each moving clock ran at 0.73262 of its rest rate, within 0.11% of the measured-speed time dilation prediction. The longitudinal acceleration was about 6% below the relativistic target. At ε = 1/16 this gap fell to 1.6%.

## Why the residue count matters

A unit y step shifts the internal coordinate by x, and a fifth power shifts it by 5x. The rectangle made from fifth powers shifts the internal coordinate by 25. On this graph that shift vanishes exactly. The corresponding [nine-residue graph](../clock/report.md) has a nonzero phase around the same rectangle and a large transverse energy floor.

For short-edge weight $K=0.20890894205034952 ε^2$ and fifth-edge weight $J=1+0.20890894205034952-K$, use the full transverse matrix

$$
(Lu)_i=\sum_{j=1,5} w_j[(4-2\cos(2πrji/25))u_i-u_{i+j}-u_{i-j}],\quad (w_1,w_5)=(K,J).
$$

At K = 0, for r = 1 or 2 and zero transverse Bloch phases, the normalized state supported equally on i = 0,5,10,15,20 has zero energy. Fifth hops preserve this set, and the long y phase there is unity. Other residue classes have nonzero long y energy, so this zero eigenvalue is isolated in the cell. The short x hopping term has zero expectation on this state and the five short y cosines sum to zero. The short-edge diagonal contributes 4K. Consequently $λ_0/ε^2$ tends to 0.83563577 for both harmonics. Their equality to leading order is a degeneracy, so this measurement alone does not resolve the two labels.

| ε | Scaled transverse floor, r = 1 | Scaled transverse floor, r = 2 |
|---|---:|---:|
| 1/8 | 0.833999 | 0.835010 |
| 1/16 | 0.835227 | 0.835480 |
| 1/64 | 0.835610 | 0.835626 |

## Measurements on one axial packet

The experiment uses the same checkerboard and affine tube as the [nine-residue test](../clock/report.md). The charged mode evolves with the exact two-endpoint weights $w_{ij}[1-γ(b_i+b_j)]$, $γ=0.001$, $b=S/\sqrt{ε^2+S^2}$, S the filtered prescribed mean. This is the charged variation of the full bond interaction at fixed neutral field. No source feedback is simulated.

Use a positive-frequency Floquet launch with width parameter 20 and peak amplitude 0.002. Sample the phase at the symplectic center every four microscopic ticks. Fit its advance from 0 to 120 and divide by the measured rate from a separate resting launch. The independent neutral speed c comes from the slope of the vacuum neutral dispersion at zero momentum. A gradient of magnitude g in the reduced mean gives a prescribed neutral slope εg, with a four-tick modulation and a ramp over 24 time units. Measure acceleration from the second difference of center positions at 24,72,120, subtract vacuum, normalize by γ times the signed reduced gradient and average both signs. The main g is 0.0001.

| ε | Harmonic | Rest rate | Moving rate | Ratio | Measured acceleration | Spectral prediction | Relativistic target |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1/8 | 1 | 0.91483 | 0.67022 | 0.732615 | 0.085246 | 0.085250 | 0.090675 |
| 1/8 | 2 | 0.91539 | 0.67063 | 0.732615 | 0.085240 | 0.085244 | 0.090675 |
| 1/16 | 1 | 0.91549 | 0.67085 | 0.732771 | 0.089421 | 0.089426 | 0.090852 |
| 1/16 | 2 | 0.91563 | 0.67095 | 0.732771 | 0.089421 | 0.089425 | 0.090852 |

The dilation comparator using measured packet speeds is 0.73338. The acceleration comparator uses central velocity v and equals $c^2-2v^2$. The spectral prediction integrates the [round 118](../../round118/packet/report.md) derivative formula over the prepared Fourier distribution. Agreement with this prediction passed the 0.005 criterion on both scales. At ε = 1/8 the discrepancy from the relativistic target exceeds the same absolute threshold.

## Gradient reversal, saturation and controls

At ε = 1/8 the first harmonic gave coefficients 0.085234 and 0.085258 separately for positive and negative gradients. At magnitude 0.000001 their average was 0.085250. At 0.008 it fell to 0.065956. The second harmonic gave 0.085244 and 0.065951 at the same two magnitudes. The bounded response therefore contributes additional attenuation at larger fields.

An exploratory phase comparison adds the central momentum times the odd endpoint displacement to the odd phase advance. This removes the leading phase shift from measuring at a displaced center. Its ratio to the predicted frequency shift integrated over the vacuum path and source ramp was 1.00053 for each harmonic at the main gradient. At 0.008 the ratio fell to 0.89594.

For comparison the five-residue controls at ε = 1/8 and the same fraction of c gave acceleration 0.08890 and 0.08854. Increasing residue count does not automatically improve the acceleration law. The 25-residue test restores access to the speed while retaining a measurable finite-scale difference.

Every sampled phase increment was below 0.092 rad. The peak bound on deviation from the checkerboard was below 0.227 across all steps, inside the unit affine tube. This is an axial envelope with an extended transverse eigenstate. A localized three-dimensional clock, an arithmetic decoder and a dynamically generated source require separate tests.

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py`. A clean repeat reproduced results.json byte for byte. The records share the format of the [nine-residue test](../clock/report.md). No results from that folder are needed to run this solver.

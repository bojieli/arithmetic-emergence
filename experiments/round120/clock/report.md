# The nine-residue arithmetic graph limits the speed of its charged clocks

Neither harmonic 1 nor 2 can reach 0.68 of the neutral speed on the specified nine-residue graph. At the accessible speed 0.5c, both clocks run within 0.6% of the expected relativistic rate, yet their longitudinal accelerations are roughly 40% and 51% below the relativistic targets. Halving ε leaves these discrepancies almost unchanged. A five-residue control and the [25-residue follow-up](../clock25/report.md) can reach 0.68c.

## Why nine changes the result

Retain the actual generators in the [round 119 arithmetic graph](../../round119/affine/sim.cpp). A y hop of length j increments the internal residue by jx modulo P. Taking the two fifth powers around a square therefore gives the phase $2π(25r)/P$ for harmonic r. For P = 9, this phase is nontrivial for both tested harmonics. The long bonds still cost transverse energy as the short bond weight tends to zero.

Write $K=0.20890894205034952 ε^2$ and $J=1+0.20890894205034952-K$. At zero transverse Bloch phases the reduced transverse matrix acting on the P-site cell is

$$
(Lu)_i=\sum_{j=1,5}w_j[(4-2\cos(2πrji/P))u_i-u_{i+j}-u_{i-j}],\quad (w_1,w_5)=(K,J).
$$

The lowest eigenvalue at ε = 1/8 was 1.356429 for harmonic 1 and 1.654856 for harmonic 2. At 1/16 it was 1.353402 and 1.655451. In contrast, the five-residue eigenvalues at 1/8 were 0.003374 and 0.004511. Treating the long y hop as an unshifted translation would miss this distinction.

## Bounding the speed

For either primitive nine-residue harmonic the lowest transverse eigenvalue occurs at zero Bloch phases. Taking absolute values lowers the hopping energy and removes the x phase. A discrete Fourier transform in the basis $\exp(2πiri' i/P)$ exchanges the two transverse directions up to a sign. Applying the same inequality there removes the y phase. The sign reversal of all hops by the checkerboard also bounds the full eigenvalue above by $C-λ_0$ with $C=12(K+J)$ and $λ_0$ the transverse minimum.

For axial wavenumber q, add $4K\sin^2(q/2)+4J\sin^2(5q/2)$ to the transverse eigenvalue. Define $x=2+0.04(f'(A)-λ)$, $y=2+0.04(f'(B)-λ)$, $z=xy-2$, $d=x-y$ with $f'(a)=-0.8+0.2\log |a|$. The temporal background samples are A = 84.79318771573914 and B = 35.209983648649875. The four-tick transfer gives

$$
\cos(0.8ω)=\tfrac12(z^2-d^2)-1,\qquad
ω_λ=\frac{0.1(x+y)z}{\sqrt{(z^2-d^2)(4+d^2-z^2)}}.
$$

Over the allowed nine-residue interval this derivative decreases with λ. For instance its logarithmic derivative in z is $2/(x+y)^2-d^2/[z(z^2-d^2)]+z/(4+d^2-z^2)$, positive since $z>0.16$, $x+y<4.01$ and $|d|<0.008$. This permits a full-band speed bound using the lowest transverse eigenvalue alone.

The solver checks the lowest cell eigenpair using row ratios on the positive eigenvector. It subtracts $10^{-8}$ from the computed minimum for the bound. Split [0,π] into 65,536 equal intervals of width Δ. Bound the axial eigenvalue from below by its midpoint value minus $(K+5J)Δ$ and the magnitude of its derivative from above by the midpoint magnitude plus $(K+25J)Δ$. Multiply these bounds through the monotone dispersion derivative and divide group speed by the neutral long-wavelength c. These are floating-point bounds with explicit mesh allowances.

| ε | Harmonic 1 upper speed / c | Harmonic 2 upper speed / c |
|---|---:|---:|
| 1/8 | 0.610671 | 0.582950 |
| 1/16 | 0.611251 | 0.583180 |

## Clock and acceleration measurements

The compact solver uses the [round 118 edge law](../../round118/packet/report.md) with γ = 0.001. For residue average P₀, put $S=(I-L/C)P_0u$, $w=u-P_0u$ and $b_ε(S)=S/\sqrt{ε^2+S^2}$. The interaction is $-γ\sum_i b_ε(S_i)M_i(w+S)$, with M half the incident weighted squared differences. Prescribe the neutral mean externally. The charged variation has edge weights $w_{ij}[1-γ(b_i+b_j)]$, because the terms linear in charged variation against a neutral difference cancel under residue summation. The affine response inside unit distance of each checkerboard sample makes the on-site derivative identical on both parities. The one-component charged update then closes exactly conditional on that mean. There is no self-consistent neutral evolution here.

Use spacing and time per tick 0.2ε in reported units. Launch a width-20 Gaussian spectral envelope on the exact positive-frequency branch with peak amplitude 0.002. Use the two-slice symplectic centroid from round 118 and sample the local complex harmonic by cubic interpolation there every four ticks. Unwrap its negative phase and fit a slope at times 0,8,…,120. Repeat with a stationary packet. Compare the slope ratio with $\sqrt{1-(v/c)^2}$ using the measured center speed.

For acceleration use a prescribed neutral mean ε times a reduced linear profile of slope ±0.0001 with the four-tick normalized ground profile and a 24-unit raised cosine ramp. Subtract the vacuum second difference of center coordinates at 24,72,120 and divide by $48^2γg$ for signed gradient g. Average the two normalized coefficients.

| ε | Harmonic | Rest rate | Moving rate | Ratio | Acceleration coefficient | Acceleration target |
|---|---:|---:|---:|---:|---:|---:|
| 1/8 | 1 | 9.33867 | 8.05436 | 0.86247 | 0.36433 | 0.60289 |
| 1/8 | 2 | 10.32010 | 8.89059 | 0.86148 | 0.29817 | 0.60289 |
| 1/16 | 1 | 18.65615 | 16.09086 | 0.86250 | 0.36626 | 0.60407 |
| 1/16 | 2 | 20.64370 | 17.78451 | 0.86150 | 0.29940 | 0.60407 |

The clock comparator is 0.86603 throughout. At ε = 1/8 the first harmonic gave 0.36431 and 0.36434 separately for the two gradient signs. At magnitude 0.000001 its mean was 0.36434. At 0.008 the mean fell to 0.31105. The second harmonic gave 0.29818 and 0.25456 at those magnitudes. The weak responses agreed with the finite-width dispersion prediction within 0.000011. Saturation does not explain the large discrepancy with the relativistic acceleration target.

For an additional phase check, add central momentum times the odd displacement to the odd phase advance, removing the endpoint shift to first order. Divide by the predicted local frequency derivative integrated over the vacuum ray and ramp. At ε = 1/8 both ratios were within 0.0002 of unity at the main gradient. Agreement with the local dispersion is compatible with failure of a universal relativistic response.

The P = 5 controls at 0.68c gave clock ratios 0.73211 and 0.73226 and accelerations 0.08890 and 0.08854 versus 0.09068. All runs stayed within 0.227 of the checkerboard under the conservative sum of neutral and charged magnitudes. The largest sampled phase increment was below 1.033 rad.

## Replay

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py` with Python 3 and a C++17 compiler. A clean repeat reproduced results.json byte for byte. The file contains cell spectra, bounds, paired summaries and separate launches. Trace columns give time, symplectic weight, primary center, intensity center, cumulative phase, minimum sampled amplitude, maximum phase increment, outer intensity fraction and peak deviation bound. Here m is reciprocal ε. The transverse mode is extended. The calculation does not demonstrate a fully localized mobile clock.

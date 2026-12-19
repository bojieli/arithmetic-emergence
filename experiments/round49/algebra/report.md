# Reading a signed product from a moving log-field packet

## Experiment and boundary of the claim

Two independently evolved copies share the same initial internal origin. One copy is transformed by a rectangle word, the other is untouched. Compare them at a fixed time by a two-channel aggregate interferometer. The detector is blind to individual internal addresses. It requires **coherent alignment of both arms**. The distinction matters because an isolated packet with no shared reference cannot reveal this product to any detector invariant under central translations.

The protocol and primary endpoint were frozen in [preregister.md](preregister.md) before GPU data generation. Its SHA-256 digest is in preregister.sha256 (`preregister.sha256`). The primary endpoint tests both correct interference readout for every ordered pair in −2 through 2 and retention of more than half the tag power in the moving aperture. This is a deterministic finite experiment. The 25 pairs collapse into five distinct preparations under the product law, with no independent replication implied.

## Operations

Use the field, detector units, carrier and exact launch of [round 48](../../round48/alias/report.md) at p=5 without a side seed. At both time samples the signal undergoes $X^aY^bX^{-a}Y^{-b}$ in path order, scatter-moving all values. X increments x and Y increments y and z by 1 and $g(x)$ respectively. The implementation walks the word one step at a time. On each x slice it suffices to track the x and z coordinates since y is restored. Let S shift z by one. For $g(x)=x$ the endpoint action is $S^{ab}$ since the net added z is $b[g(x+a)-g(x)]$. This identity is well defined across the 20-site seam modulo 5. No product is supplied to the field solver. Flat $g=0$, reversed $g=-x$, and parity $g=x\bmod2$ use the same preparation and aperture. For parity the shift is zero at even a and alternates between b and −b across x at odd a. It need not commute with propagation.

The reference U and signal V each include real field and centered time derivative. At each visible site the detector sums over hidden z, then integrates over the aperture. It computes

$$D_j=\frac{\|V-C^jU\|^2}{2\|(I-P_1)U\|^2},\quad j=0,1,\qquad C=XYX^{-1}Y^{-1},$$

using a fixed global path for channel 1 and the identity for channel 0. Here $P_1$ averages the hidden coordinates, so the denominator needs only the visible sum and intensity at each site. The main aperture has transverse radius 5 and axial half-width 5 around the reference's circular energy centroid. Neither the position nor the time depends on the unknown inputs. Global readout is a control. The trial-level decoder takes only the two intensities and returns the closest of five ideal pairs $1-\cos[2\pi(k-j)/5]$ in Euclidean distance. It has no training examples. Applying a known path once sets an orientation convention. A single channel loses the distinction between k and −k.

For a matched product trial the signal is exactly $C^{ab}U$ at all times by equivariance. If fraction f of tag power lies in the second harmonic pair, orthogonality gives the measured vector $(1-f)T_k+fT_{2k,2}$, where $T_k(j)=1-\cos[2\pi(k-j)/5]$ and $T_{2k,2}(j)=1-\cos[4\pi(k-j)/5]$. In particular the Euclidean deviation is at most $\sqrt{5/2}\,f$. The nearest-code distance between different pure templates is $\sqrt{2}[1-\cos(2\pi/5)]$, hence $f<0.309$ suffices for perfect decoding. Recovery can persist even as the packet disperses. A reversal of g reverses both the signal and the calibrated step C, leaving relative labels unchanged.

All unreferenced, shift-invariant observables on a matched arm are identical across product labels by the same equivariance. These include local visible sums, total energy, and all their histories even at rest. A constant zero prediction therefore scores at most 9/25 under this operand distribution. A single ideal zero-path interference detector can resolve at most 17/25. This readout asks whether a prepared relative operation survives motion. The graph commutator supplies the multiplication law, and the laboratory supplies the phase reference.

## Results

The moving matched primary endpoint passed. The reference center at t=240 was 95.661, compared with the nominal 96. The aperture held 97.28% of reference tag power and 89.45% of total reference energy. The largest primary template discrepancy over all labels was 0.0001091 in two-channel distance.

| Trial at t=240 | Core correct / 25 | Global correct / 25 | Single core channel / 25 | Reference tag in core |
|---|---|---|---|---|
| Moving product | 25 | 25 | 17 | 97.28% |
| Rest product | 25 | 25 | 17 | 96.47% |
| Moving product, half time step | 25 | 25 | 17 | 97.27% |
| Moving product, +10% signal tag | 25 | 25 | 17 | 97.28% |
| Moving reversed | 25 | 25 | 17 | 67.96% |
| Moving flat | 9 | 9 | 9 | 88.37% |
| Moving parity | 11 | 13 | 13 | 50.52% |

The two-channel core decoder recovered all labels for every sampled product trial including both amplitude changes, speeds and the smaller step. At +10% the maximum moving t=240 discrepancy rose to 0.263. For matched product runs the largest relative energy difference between arms was $2.23\times10^{-16}$ or less, and the integrated squared differences of their visible means were below $6.36\times10^{-32}$. Neither was used as a code. Under parity every even a induces the identity, forcing at least eight mistakes among these 15 pairs. For each nonzero b the two odd a values have the same action and opposite labels, forcing at least four more mistakes. This caps any decoder at 13/25.

The detector succeeds even when localization fails. In matched motion the reference aperture's tag fraction at t=480, 720 and 1200 was 89.08%, 33.19% and 18.12%. The corresponding energy fractions were 89.69%, 89.80% and 79.80%. Thus the late-time composite criterion fails, although all labels are still readable. A small accessible remnant can carry a nearly ideal relative code under noiseless interferometry. This provides no guarantee under uncorrelated phase drift, a mismatched origin, weak detector sensitivity, or unknown geometry.

## Reproduce

Run `python3 run.py` here for archive verification, independent word tests on larger signed inputs, and scoring. The archive contains 62 independently simulated arm pairs and 11 samples each. The larger word tests check operation semantics only. Equivalence reduction keys are the entire vector of 20 applied shifts produced by walking the path, without using target labels. The 18 columns in `samples.txt` are twist kind, a, b, speed, tag ratio, inverse step, time, reference center, reference energy, signal energy, reference tag, two global squared differences, squared difference of visible means, core reference tag, two core squared differences and core reference energy. Energies use twice the conventional Hamiltonian, which cancels in the ratios. Velocity is centered. To regenerate from the authorized CUDA host use `python3 gpu.py` then rerun scoring. The launch uses SSH, GPU index 3, an isolated temporary folder and CUDA double precision. Alternatively compile `wave.cu` with nvcc, expose one device and feed the six input columns printed from `gpu.configs()`. The spatial domain is periodic and fixed. No mesh-independent particle or underlying physical ontology follows.

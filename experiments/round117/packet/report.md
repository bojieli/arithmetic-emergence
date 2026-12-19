# Does the reversed acceleration survive at longer wavelengths?

The signed response changed from negative to positive in both harmonics. At ε = 1/8 the measured coefficients were 0.08892 and 0.08855 against a central relativistic prediction of 0.09068. This agreement applies to the component odd under reversal of the applied gradient. One-sided accelerations at fixed field strength have a growing additional contribution.

## Packet and bounded edges

Use [round 108's axial reduction](../../round108/axial/report.md), now with [round 114's bond interaction](../../round114/edges/report.md). A family of graph weights changes with scale. Set $K=K_0 ε^2$, $J=1+K_0-K$, $K_0=0.20890894205034952$. K multiplies stride one and J stride five. This keeps the checkerboard eigenvalue $C=12(K+J)$ fixed. Both length and time per tick in the reported coordinates are 0.2ε. The microscopic update still uses 0.04 times the force.

For each charged transverse harmonic, propagate the lowest transverse eigenstate and its checkerboard partner. The transverse eigenvalues are $λ_0$ and $8(K+J)-λ_0$, where $λ_0$ is K times the five-cell shape eigenvalue from round 108. Both parity components are retained in the exact logarithmic derivative about the prescribed mean and the original checkerboard. The charged sector is linearized and has no backreaction here.

Impose the mean $P_i=G_n R(t)gx_i$ in the occupied region with the same four-tick factor G as round 108. The ramp R rises by a half cosine over 24 time units, then stays one. Taper the outer 30 units to zero at the periodic seam. Smooth the mean to $S=P-L_{neutral}P/C$. Write $b_i=S_i/\sqrt{1+S_i^2}$. Each axial edge of weight w contributes with weight

    w [1 − γ (bᵢ + bⱼ)],    γ = 0.001.

The diagonal is the sum of these actual edge weights, including at nonuniform field. The checkerboard partner changes the sign of the off-diagonal entries. Transverse links have identical endpoint b. Relative to an anticommutator, the extra term in the charged acceleration is $-γ(L_{neutral} b)u$. It can matter where b is curved.

## Recovery of the signed response

Measure c from the neutral low-momentum Floquet dispersion independently at each scale. Match the central charged velocity to 0.68c on the low branch. Use the exact positive-frequency packet from round 108 with Gaussian width parameter 20 in rescaled units. Initialize both time slices using the vacuum transfer matrix. The main runs span 512 units with 2560/ε sites and evolve for 600/ε ticks. The primary center is weighted by the conserved imaginary part of the current field's inner product with the previous field at each site. A second center uses intensity.

From center positions at 24, 72 and 120 compute the second difference divided by $48^2$, subtract the vacuum result and divide by $γg$ for the positive and negative gradients separately. Their mean extracts the odd response. Main gradient magnitude is 0.0001. All coefficients below are dimensionless in the chosen rescaled units.

| ε | c | Target $c^2-2v^2$ | Harmonic 1 wave | Harmonic 1 spectral | Harmonic 2 wave | Harmonic 2 spectral |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 1.00417 | 0.07583 | −0.02102 | −0.02103 | −0.05886 | −0.05885 |
| 1/2 | 1.07647 | 0.08714 | 0.06443 | 0.06444 | 0.05676 | 0.05678 |
| 1/4 | 1.09379 | 0.08997 | 0.08407 | 0.08408 | 0.08230 | 0.08231 |
| 1/8 | 1.09808 | 0.09068 | 0.08892 | 0.08891 | 0.08855 | 0.08855 |

The spectral prediction averages $-ω''H+ω'H'$ over the launched modes, where $ω+γHΦ$ is the linearized local Floquet frequency. The weights are the squared spectral envelope times the imaginary part of the previous-slice multiplier. The code integrates the ramp for the displacement prediction. The acceleration measurement uses the constant-gradient portion. The largest wave discrepancy from the spectral calculation was below 0.000013 in the eight main cases. Intensity centers at ε = 1/8 instead gave 0.09350 and 0.09247. Changing the width from 20 to 36 at ε = 1/4 moved harmonic 1 from 0.08407 to 0.08437, toward its single-mode prediction 0.08444.

The fixed-width packet retains a spread of velocities even in the limit. Weighting $c^2-2v^2$ over the packet gives 0.09031 and 0.09041 at ε = 1/8. The four-tick profile also gives a small limiting temporal projection factor $2(1+η^3)/[(1+η)(1+η^2)]=1.00000618$, where $η=1+0.04f'(A)$. The experiment tests approach to a law at finite tolerance. It cannot establish exact equality of the asymptotic coefficients.

## Why the single-gradient result needs a separate test

For harmonic 1 the positive and negative normalized coefficients at ε = 1/8 were 0.04531 and 0.13253. Turning off γ and retaining the logarithmic derivative gave −0.04360 and +0.04360 when normalized to the same reference coupling. This contribution has the same physical sign for both applied gradients. The average logarithmic derivative contains a term quadratic in the mean, while the charged eigenvalue scales as $ε^2$. The relative importance of a fixed mean can therefore grow.

In exploratory controls taking $|g|=0.0001 ε^2$ kept the two normalized results within about 0.00073 of their mean at the three finer scales. At ε = 1/8 they became 0.08822 and 0.08959. Raising g to 0.00025 at that scale gave −0.02002 and +0.19803 despite a positive mean. A weak signed response does not guarantee positive acceleration for either experiment alone.

At ε = 1/2 and gradient 0.008 the bounded law gave 0.05198 versus 0.06509 without saturation. Keeping saturation but dropping the spatial diagonal correction gave 0.05205. The attenuation depends on field strength and the packet's position during the measurement.

## Reproduction

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py` with Python 3 and C++17. The 22 configurations include the first eight main cases and the last five exploratory one-sided controls. Law 0 uses bounded edges, 1 uses the bounded anticommutator and 2 uses unbounded edges. The three traces give vacuum, positive and negative gradients. Each row contains time, total symplectic weight, primary center, intensity center, width diagnostic, outer intensity fraction and checkerboard-partner fraction. A clean repeat reproduced results.json byte for byte.

# Can one gradient direction recover the weak acceleration law?

Scaling the prescribed neutral field down by ε while increasing the coupling slope by its reciprocal reduced the difference between the two signed-gradient measurements by a factor of 63 at ε = 1/8. For harmonic 1, the two coefficients were 0.08821 and 0.08959. The finite-width prediction was 0.08891. A nonzero difference survives at fixed reduced gradient.

## What changed

Repeat the [round 117 packet experiment](../../round117/packet/report.md) with the interaction

$$
ΔV=-γ\sum_i b_ε(S_i)M_i(w+S),\qquad
b_ε(S)=S/\sqrt{ε^2+S^2},\qquad
M_i(v)=\tfrac12\sum_j c_{ij}(v_i-v_j)^2 .
$$

P averages the five internal residues, $w=(I-P)u$ and $S=(I-L/C)Pu$. Prescribe $Pu=εΦ$, where Φ has a spatially linear gradient g, the four-tick modulation from round 117 and a half-cosine ramp over the first 24 rescaled time units. The smooth taper lies outside the occupied region. The background checkerboard is annihilated by the filter. The original logarithmic derivative sees the small mean εΦ. The bounded edge weights see the filtered Φ because ε cancels inside b.

A charged variation leaves S fixed. Cross terms linear in w vanish after summing the internal residues because S is neutral and the links permute residues. Thus the charged tangent uses weights $c_{ij}[1-γ(b_i+b_j)]$ on both diagonal and neighbor terms. This test cannot distinguish using w+S from w alone in M at a prescribed background. Their neutral source dynamics require a separate calculation.

## Packet and one-sided measurement

Use γ = 0.001. Short and long bond weights are $K_0 ε^2$ and $1+K_0-K_0 ε^2$ with $K_0=0.20890894205034952$. Both spatial and temporal steps in rescaled units are 0.2ε. Propagate the two transverse parity components of a charged axial Gaussian packet, retaining the checkerboard term in the on-site derivative. The width parameter is 20. The central velocity is 0.68 times each graph's neutral low-momentum speed. The spectral prediction averages the weak local dispersion derivatives over the exact vacuum launch, as in [round 108](../../round108/axial/report.md).

From the symplectic centroid form $D(X)=[X(120)-2X(72)+X(24)]/48^2$. Each coefficient uses a separate signed gradient and a vacuum run, $[D(X_g)-D(X_0)]/(γg)$. Both columns are normalized by their own gradient sign. The mean selects the response odd in g. Here the magnitude of g is 0.0001.

| ε | Harmonic | Positive gradient | Negative gradient | Spectral prediction |
|---|---:|---:|---:|---:|
| 1 | 1 | −0.02154 | −0.02051 | −0.02103 |
| 1 | 2 | −0.05922 | −0.05850 | −0.05885 |
| 1/2 | 1 | 0.06373 | 0.06513 | 0.06444 |
| 1/2 | 2 | 0.05624 | 0.05729 | 0.05678 |
| 1/4 | 1 | 0.08333 | 0.08481 | 0.08408 |
| 1/4 | 2 | 0.08174 | 0.08285 | 0.08231 |
| 1/8 | 1 | 0.08821 | 0.08959 | 0.08891 |
| 1/8 | 2 | 0.08800 | 0.08908 | 0.08855 |

All 16 one-sided coefficients passed the 0.005 absolute spectral tolerance. The central target $c^2-2v^2$ at ε = 1/8 was 0.09068. At that scale the intensity centroid gave 0.09349 for the harmonic 1 odd coefficient. The center convention remains a larger source of variation than the one-sided bias at this gradient.

Disabling γ at ε = 1/8 gave −0.000681 and +0.000681 normalized to the reference coupling. Their mean was effectively zero. The original logarithmic background still produces an even acceleration. The smaller mean keeps it bounded over the tested sequence.

## Gradient and measurement precision

At ε = 1/8 for harmonic 1, decreasing g to 0.000001 gave 0.088899 and 0.088912. Increasing g to 0.008 gave 0.01663 and 0.12675. The odd response at the stronger gradient fell to 0.07169. Without saturation it was 0.09092. Dropping only the nonuniform edge diagonal correction gave 0.07176.

The numerical normalization matters. At g = 0.0001 the rescaled odd acceleration was $8.89\times10^{-9}$. The prescribed mean gradient in those coordinates was εg. In original microscopic length and time units, both rescaled by ε to obtain the analysis coordinates, the mean gradient was $ε^2 g=1.5625\times10^{-6}$ and the odd acceleration about $1.11\times10^{-9}$. The ratio to γ times the original gradient is therefore about 0.7112. The finite coefficient 0.08890 refers to the reduced variable Φ. The modified microscopic susceptibility grows as $1/ε$.

A smaller signal makes precise estimation harder. For an exploratory noise calculation, assume independent position errors of standard deviation σ at each of the six center readings for a positive-gradient and vacuum pair. The coefficient standard deviation is $\sqrt{12}σ/(48^2γ|g|)$. Combine it in quadrature with measured bias relative to the finite-width spectral prediction. Among the seven tested gradients at ε = 1/8, harmonic 1, the best g was 0.00001 for σ equal to $10^{-10}$ or $10^{-9}$ and 0.0001 for σ equal to $10^{-8}$ or $10^{-7}$. At σ equal to $10^{-8}$ the resulting root mean square error was 0.000718. These are hypothetical instrument errors. The simulator provides the full field and exact observation times.

## Replay

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py` with Python 3 and C++17. The 18 cases in results.json use law 0 for bounded edges, 1 for the anticommutator control and 2 for an unbounded response. The traces contain vacuum and both gradient signs in the same order and units as round 117. precision.json contains the exploratory measurement analysis. The field is prescribed and the packet obeys tangent dynamics. Stability of a self-consistent source and full nonlinear wave remains untested here.

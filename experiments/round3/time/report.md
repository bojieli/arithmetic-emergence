# Reading a local clock under independent errors in both frames

The localized oscillation from round 2 provides a repeatable time standard. We can strengthen the original restriction to zero initial velocity. The new estimate below permits arbitrary square-summable errors in both initial frames, within an explicit open neighborhood on the infinite graph. It controls pointwise amplitude, without assuming that the total squared displacement error is uniformly small at late times.

## Statement

Use the particle rule and notation in the single-site study. Set $M=L+V_*P_e$, $C=I-M/8=\cos\Omega$. Let $a$ be its localized eigenvector at eigenvalue 12, normalized to $a(e)=1$. Set $u_0=a+h$ and $u_{-1}=C u_0-p$ with

$$
\|h\|_2 + J\|p\|_2 < 0.07,\qquad J=\sqrt{4(9\sqrt3\pi/8+1/4)}<5.1 .
$$

Then for every integer tick the absolute error at every vertex relative to $a\cos(2\pi t/3)$ is less than 0.07. This is pointwise orbital control at the precise resonance. No uniform parameter interval is asserted.

## Proof

The adjacency convention gives $0\le L\le 8I$. The positive rank-one perturbation M has no spectral subspace of dimension two above eight, because that subspace would contain a vector vanishing at e. Since 12 is an eigenvalue, $\sup\sigma(M)=12$. The linear comparison solution has error

$$
\cos(t\Omega)h+\frac{\sin(t\Omega)}{\sin\Omega}p.
$$

The first term is at most $\|h\|_2$ pointwise. For the second term, Cauchy–Schwarz at a site x bounds the squared point evaluation norm by the diagonal of
$$
(\sin^2\Omega)^{-1}=4(M^{-1}+(16I-M)^{-1}).
$$
Inverse quadratic forms at zero are interpreted by monotone regularization. The last resolvent is bounded by 1/4 and the first by the inverse form of L. The infinite graph has no nonzero square-summable constant mode.

Write $L_Z$ for the Laplacian along the central step $Z=XYX^{-1}Y^{-1}$. Unitary telescoping gives
$$
\|(Z-I)f\|\le 2\|(X-I)f\|+2\|(Y-I)f\|,\qquad L+L_Z\le 9L.
$$
Consequently the diagonal inverse of L is bounded by nine times that of the enlarged operator. Fourier transform in the central coordinate gives a two-dimensional nearest-neighbor Laplacian with unit-modulus edge phases plus $2-2\cos k_z$. In the heat kernel expansion each walk has a unit phase, so taking absolute values bounds its diagonal by the phase-free kernel. Integrating over frequency and positive time gives the cubic lattice Green function bound
$$
\frac{1}{(2\pi)^3}\int_{[-\pi,\pi]^3}\frac{d^3k}{4\sum_j\sin^2(k_j/2)}
\le \frac{\sqrt3\pi}{8}.
$$
Use $4\sin^2(k_j/2)\ge 4k_j^2/\pi^2$ and enclose the cube in a ball of radius $\sqrt3\pi$. These estimates justify the diagonal inverse forms and give J. The comparison center stays above 0.43 in magnitude, and the exterior stays below 0.32 since the ideal exterior sup norm is at most 1/4. The switch never changes. This verifies the nonlinear equation for the comparison solution.

**Single-site corollary.** At launch amplitude 1.14, the bounds in the particle proof give center magnitude above 0.452 and exterior below 0.300. Thus even with $\|h\|_2+J\|p\|_2<0.019$ about the single-site preparation, the same branch persists and the center sign is positive, negative, negative in succession. The argument establishes a clock readout under these errors, without extending the 52% concentration guarantee to general velocity errors.

## Finite check

For q = 7, 11 and 13, recompute the resonant value for the periodic group. Normalize seeded displacements to norm 0.018 and independent centered velocity errors to norm 0.006. Use spread-out errors, errors on the first five enumeration indices, and errors at the center. Test the full nonlinear update for 512 ticks per run. Two consecutive center signs recover tick modulo three. Positive now means zero, negative after positive means one, and negative after negative means two. All 4,608 decodings agreed. Maximum absolute profile error was 0.018 and sampled relative drift in the fixed-branch quadratic was below $7\times10^{-15}$. Finite checks are distinct from the infinite-volume proof.

A single frame cannot distinguish the two negative phases on the ideal orbit. Even two consecutive frames cannot count missing full cycles. The recurrence and a choice of forward ordering were supplied. Reading a stable clock does not generate the ordering itself.

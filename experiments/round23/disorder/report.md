# Reading the ring twist through disorder

**Two applied fluxes determine the sign of the cosine of the hidden twist. Three recover its oriented phase modulo a full turn.** Neither protocol needs the unknown on-site frequency floor. The physical interpretation as winding parity requires a separate calibration of the relation between winding and twist.

## A single-cycle theorem

Use a ring of $N\ge3$ sites. The squared-frequency matrix H has arbitrary real diagonal $d_j$ and forward entries $-t_j e^{i\theta_j}$, with the reverse entries given by conjugation and $t_j>0$. Add a controlled phase $\alpha$ to the closing link. All other parameters remain fixed during the measurement. The net phase is $\Phi+\alpha$ where $\Phi=\sum_j\theta_j$. Local rephasing moves this phase to a single edge.

In the determinant of $H-\lambda I$, a permutation consisting of fixed points and transpositions cancels every link phase. Only the two oriented full cycles retain a phase. Their signs including the negative hops are both negative. Hence
$$
\det(H-\lambda I)=P(\lambda)-2\left(\prod_j t_j\right)\cos(\Phi+\alpha),
$$
where P is independent of flux. The lowest eigenvalue strictly decreases as the cosine increases. Indeed, at the lower-cosine ground eigenvalue the higher-cosine determinant is strictly negative, while far below the spectrum it is positive. A strictly lower root must exist. This proof also allows degeneracy.

Consequently the measured lowest squared frequency is minimized uniquely in flux modulo $2\pi$ at $\alpha=-\Phi$. Comparing settings zero and $\pi$ gives a lower value at zero iff $\cos\Phi>0$. The two readings tie at quadrature. The argument uses the same ring for both readings and presumes stability when interpreting eigenvalues as squared frequencies.

## A three-setting local probe

For a positive definite stiffness at every setting, apply unit static forcing at one site and read its displacement $\chi=(H^{-1})_{00}$. The same argument works for a common positive shift of H. Deleting that site gives an open chain minor M with positive determinant independent of the phases. By the cofactor formula,
$$
y(\alpha)=1/\chi=A-B\cos(\Phi+\alpha),\qquad B=2\prod_j t_j/\det M>0.
$$
Here A is unknown. The pair
$$
\left(\frac{y(\pi)-y(0)}2,\ y(\pi/2)-\frac{y(\pi)+y(0)}2\right)=B(\cos\Phi,\sin\Phi)
$$
recovers the oriented angle by atan2. A calibrated direction of applied flux is essential. With absolute error at most $\epsilon$ in each inverse response, the two-setting sign is guaranteed if $B|\cos\Phi|>\epsilon$. The vector error is at most $\sqrt5\epsilon$, giving an angle error at most $\arcsin(\sqrt5\epsilon/B)$ when that ratio is below one. Noise on the raw displacement requires conversion before using this bound.

## When is it parity?

For the specific round 22 coupling $\rho=1/2$, circumference 12 and fixed harmonic r, write $h=1/n$. The clean twist is
$$
\Phi=12n\arctan\left[\tfrac n2\sin(2\pi r/(12n^2))\right]\longrightarrow\pi r .
$$
The sign test reads even winding at positive cosine and odd at negative cosine whenever the wrapped discrepancy from $\pi r$ is below $\pi/2$. Arbitrary positive changes of link magnitudes and on-site energies preserve this test if the total phase stays fixed. Disorder that also changes the phase enters the same discrepancy budget. An unknown extra phase of $\pi$ exchanges the two parities exactly. The readings cannot separate its origin from winding. Nor can they distinguish windings with the same total phase.

For $r=0,\ldots,6$ we found the wrong parity for 3 at unit spacing and for 5 and 6 at spacing 1/2. There were no errors at spacings 1/4, 1/8 and 1/16. The maximum wrapped discrepancies on those three finer meshes were 0.993, 0.244 and 0.061 radians. This is a fixed-harmonic limit. High harmonics near the end of the finite internal band need not obey it.

## Detectability and tests

A cut link makes all phases removable and B zero. Even an intact ring can be poorly conditioned. For unit hops and constant diagonal $2+\mu=2\cosh\gamma$ with $\mu>0$, the open chain determinant of length m satisfies $D_m=(2+\mu)D_{m-1}-D_{m-2}$ with $D_0=1,D_1=2+\mu$. Thus $B=2\sinh\gamma/\sinh(N\gamma)$. At $\mu=0.12$ it falls from 0.08958 at eight sites to $9.69\times10^{-20}$ at 128. This comparison keeps lattice parameters fixed as the ring grows. It is distinct from refining a fixed circumference. The determinant theorem assumes a single cycle. Additional paths and flux-dependent local changes require a new analysis.

Run python3 run.py. The script eliminates the complex ring directly, computes ground energies by testing positive pivots under spectral shifts, and checks the modulation amplitude independently by the open-chain recurrence. The 480 rings have 3 to 24 sites, hopping magnitudes uniform on [0.55,1.45], and diagonal equal to the incident magnitudes plus a uniform positive floor on [0.06,0.18]. All ground comparisons passed. The largest angular error was below $1.65\times10^{-12}$ radians. For the refinement test the floor interval is scaled by $0.5/(0.12n^2)$ in the normalized matrix.

For the noise experiment use twelve sites, equal numbers of exact zero and half-turn phases and independent uniform inverse-response errors in $[-0.0002,0.0002]$. Multiply the closing magnitude by the indicated factor before constructing each diagonal. All readings are synthetic.

|Closing factor|Median B|Correct out of 2,000|Guaranteed by error bound|
|---:|---:|---:|---:|
|1|0.01947|2,000|2,000|
|0.1|0.00529|2,000|2,000|
|0.01|0.000658|2,000|1,999|
|0.001|0.0000678|1,562|2|
|0|0|1,027|0|

At a cut the residual accuracy is chance. Unknown floors cancel in the sign test but still influence the available signal.

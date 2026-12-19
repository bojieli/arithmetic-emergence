# Two transverse stress channels from spatially varying clocks

**A finite multiplet can have two equally strong linear transverse-traceless stress channels at every wavevector.** Twelve uncoupled plane-wave clocks directed toward the vertices of an icosahedron achieve this. The dynamical response still distinguishes directions and vanishes on the light cone after removal of local contact terms. The construction separates the rank of a stress readout from the poles of a propagating field.

## Additional assumptions

Take independent copies of the classical complex field $\ddot\phi-\Delta\phi+(1-\alpha\log|\phi|^2)\phi=0$, with $\alpha=0.1$. Stay in the constant internal harmonic. Average the actions and stresses over the N fields. Use exact unit-modulus solutions $\phi_n=\exp[i(\omega t+K n\cdot x)]$, with $K=1/4$, unit directions n and $\omega=\sqrt{1+K^2}$. Counterpropagating directions have equal weights, canceling net energy flux. The stationary stresses come from nondecaying backgrounds in unbounded space. These are additional fields and prepared gradients. Superposing them inside one logarithmic field does not in general solve its equation. The construction assumes ordinary space and its rotations.

The homogeneous control has $K=0,\omega=1$ and identically zero gradient coupling, regardless of the number of fields. The code represents its TT channel by zero direction vectors, so no scalar denominators survive in the reported response. The other three sets are the pair $\pm e_x$, the six directions $\pm e_i$, and normalized cyclic permutations of $(0,\pm1,\pm\varphi)$ with independent signs and $\varphi=(1+\sqrt5)/2$.

## Rank before solving the equations of motion

For a perturbation $1+a_n+ib_n$ multiplying each background, the anisotropic part of the covariant spatial stress to first order is

$$
\delta T_{ij}^{(n)}=2K^2 n_i n_j a_n+K(n_i\partial_j b_n+n_j\partial_i b_n)
\quad\text{modulo trace}.
$$

Take external Fourier vector $\mathbf q$ of length q and unit transverse directions u,v. Use orthonormal tensors $E_+=(uu^t-vv^t)/\sqrt2$ and $E_\times=(uv^t+vu^t)/\sqrt2$. The phase-gradient term vanishes after TT projection. Define $(g_n)_A=n^t E_A n$ and denote the mean by brackets. The two stress components are $2K^2\langle g_n a_n\rangle$. The normalized Gram matrix $G=\langle g_ng_n^t\rangle$ measures rank for independently variable amplitudes. Locking the amplitudes together could remove this rank completely.

The six axial directions and the twelve icosahedral directions both have $\langle n_i n_j\rangle=\delta_{ij}/3$, hence isotropic background stress. With propagation along z the axial set lacks an xy shear, giving Gram eigenvalues $0,1/3$. For the icosahedral set the fourth moments are $\langle n_i^4\rangle=(1+\varphi^4)/[3(1+\varphi^2)^2]=1/5$ and $\langle n_i^2 n_j^2\rangle=\varphi^2/[3(1+\varphi^2)^2]=1/15$ for distinct indices. Odd moments in any coordinate vanish. Contracting this fourth moment with the traceless tensors gives $G=(2/15)I_2$ for every orientation.

## Dynamical test with a tensor probe

Use a prescribed TT metric perturbation $\sum_A h_A E_A e^{i\mathbf q\cdot x-izt}$ with minimal coupling. This is an external probe with no gravitational equation. The perturbed spatial Laplacian drives the real equation by $K^2 g_n^t h$. With $X=q^2-z^2$ and $d=K n\cdot\mathbf q$, the Fourier system is

$$
\begin{pmatrix}X-2\alpha&2i(\omega z+d)\\-2i(\omega z+d)&X\end{pmatrix}
\binom{a_n}{b_n}
=\binom{K^2g_n^t h}{0}.
$$

The induced covariant TT stress divided by $2K^4$ is $\chi h$, where

$$
\chi(z,\mathbf q)=\left\langle g_n g_n^t\frac{X}{D_n}\right\rangle,\qquad
D_n=X(X-2\alpha)-4(\omega z+d)^2.
$$

This excludes explicit metric variation of the isotropic pressure term, which is local and has no dynamical pole. At $z=\pm q$ and $q>0$, $|D_n|\ge4q^2(\omega-K)^2>0$ and $X=0$. This excludes a propagating massless tensor pole even for a continuous uniform distribution of directions. A uniform distribution restores rotation symmetry of the response because the angular integral is invariant. The same bound works in a neighborhood of either lightlike frequency at fixed nonzero q by compactness. It makes no claim of uniformity as q tends to zero.

Set $q=1$. Then $D_n(0)\ge0.55$, $D_n(\pm1)<0$, and $D_n(\pm8)>0$ for all orientations. There is exactly one real root in each of the four intervening intervals because the polynomial has degree four. This stable test sector avoids the growing long-wavelength modes of the full theory. For example any one carrier with $\mathbf q$ perpendicular to n has a negative squared frequency for $0<q^2<2\alpha$. The static susceptibility below is a linear response at the chosen q.

| Directions | Probe direction | Gram eigenvalues | Static susceptibility eigenvalues | Distinct positive TT poles |
|---|---|---|---|---:|
|Homogeneous|any|0, 0|0, 0|0|
|Single pair|z|0, 0.5|0, 0.625|2|
|Six axial|z|0, 0.333333|0, 0.416667|2|
|Six axial|(1,1,1)|0.111111 twice|0.155039 twice|4|
|Icosahedron|z|0.133333 twice|0.166667, 0.181630|10|
|Icosahedron|vertex|0.133333 twice|0.177778 twice|4|
|Icosahedron|(1,2,3)|0.133333 twice|0.170827, 0.181152|24|

All directions are normalized. For the generic icosahedral example the 24 positive-frequency residues each have rank one. Along a vertex the four positive frequencies 0.285567, 0.445348, 2.349858, 2.509639 each have a rank-two residue. Degeneracy along one symmetry direction is therefore a weak diagnostic. The extra angular dependence originates in d in the scalar propagator. Even in the static case, expanding the denominator in powers of $d^2$ probes sixth and higher moments beyond those fixed by G.

## Computation

Run Python 3 on run.py. The standard-library script writes results.json. It checks 400 additional directions distributed by a golden-angle spiral plus the four named directions. It bisects the four intervals for each visible scalar mode, groups positive roots within $10^{-10}$, sums $g_ng_n^t X/(N D'_n)$ at each pole and counts absolute residue eigenvalues above $10^{-10}$. Matrix entries in the output are ordered plus-plus, plus-cross, cross-cross. Negligible negative Gram eigenvalues of order $10^{-16}$ reflect floating-point subtraction.

For an independent response check, the code integrates the driven linear equations at generic orientation, for $z=0.3+0.25i$ and $1+0.25i$. It uses variables $e^{izt}(a,b,\dot a,\dot b)$, zero initial data and unit real-equation forcing after removing the carrier of the drive. Transients in these variables decay as $e^{-0.25t}$. Fourth-order Runge–Kutta with step 0.025 through time 120 gave maximum matrix-entry discrepancies of $4.63\times10^{-15}$ and $1.76\times10^{-15}$ against the algebraic response. This is a steady forced check of the linear system. It does not evolve nonlinear backgrounds or test their preparation.

The negative result concerns these free copies and their linearized stress. It leaves open interactions that generate new collective modes. Two independent shear observables alone give no gauge constraints, universal coupling or dynamical gravity.

# Can increasing the number of coupled fields change the force range?

At each site replace the single complex field by N distinguishable complex components. These are species, not particles or microstates. Retain the nearest-neighbor energy separately for each. Introduce one local auxiliary real variable s. With density departures $d_j=|\psi_j|^2-1$, use the positive on-site energy
$$
V=\frac12s^2+\frac12\sum_j(d_j-s)^2 .
$$
Minimizing gives $s=\sum_jd_j/(N+1)$. The density stiffness is $I-\mathbf1\mathbf1^T/(N+1)$. Its eigenvalue along the common direction is $g=1/(N+1)$, and all N−1 independent differences have eigenvalue one. This softening follows from the specified shared variable. The original model contains no such mechanism. The new variable has no time derivative or independently propagating degrees of freedom.

The linear static response to a small potential coupled to each density is diagonal in these channels. For a potential in component i only, the amplitude response of j at distance r along an axis is
$$
\delta_{ij}G_2(r)+[G_{2g}(r)-G_2(r)]/N,\qquad G_s=(L+s)^{-1}.
$$
Here L is the positive graph Laplacian in the neutral sector. If all source components are equal, each field responds as $G_{2g}$. Removing the shared variable leaves only $G_2$ for every N. The common range is $1/[2\,\mathrm{asinh}(\sqrt{2g}/2)]$, asymptotic to $\sqrt{N/2}$. At 64 edges the common response relative to the massless Green function reaches 0.91347 at a million components. However that experiment drives each component at fixed strength. Keeping the summed forcing fixed divides the symmetric per-component response by N. A source on one component produces just $9.13\times10^{-7}$ of the unscreened signal in a different component at N = one million. A detector summing over all N components has different normalization. There is no derivation of a gravitational charge or a universal coupling.

For a mode with spatial eigenvalue K, squared frequencies on the common branch are $K(K+2g)$ and on the other branches $K(K+2)$. The ordinary sound law persists on the relative branches, but the common branch becomes quadratic in wavenumber when g is negligible. The exact calculation evaluates N through $10^{24}$ by symmetry reduction. It does not simulate that many fields. We compared explicit matrix solves at N = 2, 5, 13, 31 against the reduced responses. The infinite lattice integral uses the round 10 method with a fourth-power change of variable to resolve small transverse momenta. Changing quadrature order 112 to 160 gives changes below $10^{-9}$ of the massless response. Smaller deviations should not be interpreted as measured.

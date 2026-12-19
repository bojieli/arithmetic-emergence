# A two-soft-wave obstruction at fourth order

## Result

In the three-dimensional neutral sector of the same periodically driven field, take two soft waves each of physical wave number norm one. For integer $32\le n\le62$, there is an all-positive temporal phase resonance with two high-frequency partners. The two soft waves have the same spatial direction here. At n=63 use soft waves of opposite directions. At $n\ge64$ the sum of the four positive phase advances is strictly less than one turn for every choice of partners and directions. These are continuous-momentum statements at each fixed n.

The interaction coefficient evaluated on this resonance is nonzero for both stencils and any nonzero strength. Consequently a smooth exact energy with nonnegative quadratic weights and strictly positive weight on the soft wave cannot have bounded cubic and fourth-order plane-wave coefficients per site in growing volume, under the precise hypotheses below. This argument can apply even if positivity is lost by vanishing at all high frequencies. The contribution requires a second-order intermediate mode. Its coefficient need not describe an unprepared finite-time experiment directly.

Read [the cubic argument](../../round247/resonance/theorem.md) for the wave conventions, the potential, and the free quadratic. The dynamics here are identical. The [three-wave threshold](../../round264/cutoff/report.md) concerns one soft and two high waves.

## A coefficient calculated on formal initial data

Give four travelling modes distinct formal labels 1 through 4, even when two have the same wave vector. Complexify the real Taylor polynomials. The amplitudes are independent formal variables. Only square-free monomials in these four labels are needed. The linear state on mode i has temporal values $X_{i,r}$ normalized to one at tick zero, previous value $\zeta_i$ and four-tick multiplier $\rho_i=e^{-i\theta_i}$. Use $p_i$ for spatial momenta and write

$$
K(p,q)=\gamma T(p)T(q)T(p+q)[D(p)+D(q)+D(p+q)].
$$

This is the quadratic force coefficient for two distinct input labels, with the full permutation factor included. The potential has terms of degrees 3, 5 and 6 or higher. In particular there is no direct cubic force.

For each pair set $p_{ij}=p_i+p_j$, $\rho_{ij}=\rho_i\rho_j$. Define its second-order field Y by

$$
Y_{ij,r+1}=R_r(p_{ij})Y_{ij,r}-Y_{ij,r-1}
+.04 K(p_i,p_j)X_{i,r}X_{j,r},\qquad
Y_{ij,r+4}=\rho_{ij}Y_{ij,r}.
$$

The initial two-vector is the inverse of $\rho_{ij}I-P(p_{ij})$ applied to the four-tick forced response from zero. The determinant is $\rho_{ij}(2\operatorname{Re}\rho_{ij}-\operatorname{tr}P)$. All such denominators have certified separation from zero at the chosen resonance. This prescribed initial quadratic term is called preparation in the experiment.

Write $w(A)$ for the linear state plus this quadratic correction in formal amplitudes. For the four-tick evolution F, the state $F(w(A))$ agrees through degree two with $w(\rho A)$ on the square-free monomials. At degree three the coefficient complementary to label i is the response from zero at momentum $-p_i$, with force

$$
B_{i,r}=\sum_{j\ne i} K(p_j,p_k+p_l)X_{j,r}Y_{kl,r},
\qquad \{k,l\}=\{1,2,3,4\}\setminus\{i,j\}.
$$

This construction fixes the intermediate wave amplitudes analytically without using measured energy changes.

## A necessary identity for any putative invariant

Assume a Taylor expansion through degree four, stationary at the vacuum, and invariant under four ticks. As in the [open-set proof](../../round247/resonance/extension.md), spatially average after restriction to the neutral sector. The homogeneous shear and sixth-power response remove a possible linear term. Suppose its free quadratic has bounded nonnegative weights $w_i$ on the participating travelling modes and the soft weight stays bounded away from zero on approach to the selected resonance. Assume the quadratic symbol is bounded on the intermediate modes too, and the mixed cubic and quartic coefficients stay bounded on bounded plane-wave inputs after division by volume.

For this energy I, set $J(A)=I(w(A))$. Its quartic coefficient on the four labels is bounded by the preceding assumptions and the pair denominator bounds. In the difference $I(F(w(A)))-I(w(\rho A))$, only contraction of the quadratic gradient on a free wave with the complementary third-order response contributes at degree four. Terms involving a cubic energy gradient have degree at least five. In particular no guess about the unknown cubic energy term enters the result.

The contraction for each mode, with the overall coefficient divided by two for convenience, is

$$
C_i=-\frac{i_{\mathrm{imag}}\theta_i n^2}{8}\sum_{r=0}^3 X_{i,r} B_{i,r},\qquad i_{\mathrm{imag}}=\sqrt{-1}.
$$

One verification uses preservation of the free quadratic during each remaining linear propagation. At a forced tick, the previous coordinate on the complementary mode changes by $-.04 B_{i,r}$ just before the linear update. Its pairing with the incoming free mode is $-.04 B_{i,r}$ times $i_{\mathrm{imag}}\Omega_i X_{i,r}/h$ by Hamilton's equation for the per-mode generator, $\Omega_i=\theta_i/(4h)$. Here the quadratic transported to that tick generates phase rotation on the correspondingly transported free mode. Dividing by two gives the displayed coefficient. The code theory.py independently propagates the force through all ticks and contracts with the original quadratic at the output.

Invariance requires

$$
(\rho_1\rho_2\rho_3\rho_4-1) [J]_{1234}/2+\sum_i w_i C_i=0 .
$$

The interval certificate shows that every $C_i/(\theta_i n^2)$ has strictly positive real part. Thus positive weights cannot cancel. The first factor tends to zero on discrete tori approximating the resonance with exact spatial closure. The second term stays bounded away from zero, giving the contradiction. Opposite momenta at n=63 refer to two distinct travelling branches in the complexified variables. The argument does not require complex-valued laboratory fields.

The coefficient divided by two corresponds to identifying the two soft labels for the repeated-wave experiments at $n\le62$. On a detuned finite ring the actual free energy observable also includes the phase change of its quadratic expression on the prepared pairs. In notation above this adds $(\prod_i\rho_i-1)[Q(w(A))]_{1234}/2$. The scorer includes this term. Real conjugate waves provide twice the real part. Pair responses with repeated individual labels other than the two soft labels cannot contribute to this coefficient and are unnecessary at launch.

## Certification and limitations

Use $q=.2/(n\sqrt3)$ and momenta $(q,q,\pi-\beta,\pi+\beta-2q)$ along each coordinate for n through 62, then $(q,-q,\pi-\beta,\pi+\beta)$ at 63. The interval program quartic.py takes a floating estimate of $\beta$ only to select a bracket. Using the 80-digit interval operations and cosine bound in cubic.py, enclose the real part of $\rho_4-\rho_1\rho_2\rho_3$ at both endpoints and require opposite signs. The imaginary part of the three-factor product stays positive, that of the fourth multiplier stays negative. Hence at a zero the total phase is one turn. Each individual phase is in $(0,\pi)$. Evaluate the pair inverses and weighted force pairings over the entire bracket. Both interaction laws are checked at .32. The coefficient scales exactly as $\gamma^2$. Both drive conventions are tested in the resulting 64 cases (`certified.json`).

At $n\ge64$ the low eigenvalue is at most $(1+K_0)/64^2$. The cosine of its phase plus the cosine of the corner phase is bounded below by $2.8379\times10^{-6}$. The transfer half trace is strictly decreasing on this interval of spatial eigenvalues. This excludes the stated two-soft all-positive resonance above the threshold. It does not exclude other combinations, higher orders or off-resonant transfer. The fixed-resolution obstruction does not imply a failure of energy conservation at fixed physical momenta in a continuum limit.

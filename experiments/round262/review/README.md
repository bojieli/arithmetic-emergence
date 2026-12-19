# R262. Independent review of the R247 extension

## Verdict

I find the argument valid under the clarified assumptions in [extension.md](../../round247/resonance/extension.md). My initial review flagged three points now made explicit in that file. Every active side must grow at a fixed microscopic refinement. Positive semidefiniteness is required throughout the neutral spectrum, even if strict positivity is sought only at long wavelengths. The cubic bound concerns mixed coefficients of three plane waves normalized by field amplitude per site. A bound on a single plane wave tested in isolation could be vacuous by momentum conservation.

A stronger quantitative conclusion is available for a common finite quadratic range. If the largest mixed cubic coefficient is B_N and the shortest active side is N_min, then the entire quadratic symbol is O(B_N/N_min), with a range-dependent constant. This part needs no limiting symbol assumption. The proof below is independent of the numerical checks.

The statement concerns the neutral restriction of the spatially averaged, volume-normalized invariant. It allows an energy with higher-order leading terms or energy carried by other sectors. It does not establish unbounded growth, instability, a failure of approximate conservation at long wavelength or impossibility on a single finite box.

## Logical checks

1. **Neutral restriction and translation averaging.** Equal counter components remain equal. Counter twists disappear, so the restricted nonlinear map commutes with ordinary translations in the active directions. Averaging translates of an invariant preserves invariance and removes Fourier interactions with nonzero net momentum. The resulting extensive invariant should be divided by the volume once. A per-site invariant already has this normalization. Use amplitudes of order one in physical coordinates, equivalently Fourier coefficients with a volume divisor in the forward transform. Bounds for waves normalized to unit total norm would differ by volume powers.

2. **Stationarity at the vacuum.** Only the homogeneous mode can enter the averaged linear functional. For the printed drive the period matrix has half trace strictly below 1, hence no eigenvalue 1. For tuned coefficients the positive homogeneous periodic solution e gives v_t=m_t/e_t and p_t=e_t e_{t−1}(v_t−v_{t−1})/h. The period derivative is a nontrivial shear in v. Its only fixed linear functional is a multiple of p. Starting at (v,p)=(z,0), the homogeneous sixth-order potential yields Δp=−h z⁵ Σ e_j⁶/n²+O(z⁹) and Δv=O(z⁵). The increment of an invariant with continuous first derivative near zero equals its linear differential on this change plus o(z⁵), by integration along the short segment. It follows that the p coefficient vanishes. This step uses continuity of the derivative near zero. A cubic Peano expansion at zero alone would not justify differencing two remainders at fifth order.

3. **Quadratic diagonalization.** At a generic momentum k, the two temporal eigenvectors have distinct multipliers exp(±iθ). If H(k) is the Hermitian two-slice symbol, P(k)* H(k) P(k)=H(k) annihilates the cross entry in this eigenbasis. Translation averaging removes other spatial momenta except conjugate partners. The positive-frequency amplitudes at k and −k are independent complex coordinates for the real pair of spatial modes, so their energy weights may differ. The exact positive Floquet quadratic supplies a basis of branch norms. Its Hamiltonian generator multiplies the positive temporal branch by −iΩ with Ω=θ/(4h)>0. Scaling each branch by its nonnegative weight preserves this sign. Equivalently, both the free period map and the Hamiltonian matrix of an invariant quadratic commute and are simultaneously diagonal on this simple band. The reflected k branch supplies the conjugate of the other temporal branch at k. One cannot silently assume evenness of the individual travelling-wave weights.

4. **Cubic coefficient.** The cubic spatial vertex on three distinct waves with net momentum zero is −γ T₁T₂T₃(D₁+D₂+D₃). Summing over the six ordered placements of the three factors gives this from the ordered edge term (Dᵢ+Dⱼ−Dᵢ₊ⱼ)/2. At coincidence the multiplicity is halved. In particular the distinct-wave coefficient stays nonzero in a small neighborhood of the certified equal-wave resonance. The four transported cubic kicks add because their brackets have order four. With initial linear functional zero, the cubic equation for the mixed coefficient J_N is, up to a consistent choice of sign for all phases,

       (exp(−iΣθᵢ)−1) J_N = −i G_N Σ Ωᵢ wᵢ .

   Here G_N is the nonzero interaction coefficient, including the four-point temporal sum, and wᵢ are quadratic weights relative to the positive free energy. This equation follows at each finite volume. No derivative bound for a fourth-order remainder, uniform Taylor radius in volume, or exchange of large-volume and small-amplitude limits occurs. Actual invariance is used at each volume before taking limits.

5. **Open resonant family.** At the diagonal resonance the certified half traces are negative and strictly between −1 and 0. The residual c(2x²−1)−2c(x)²+1=0 implies 2θ₁+θ₃=2π on those branches. Its derivative is −sin θ₃ times the derivative of this angle sum with respect to x=cos q. The first and second momenta have equal directional derivatives by symmetry, and sin q≠0. Therefore one scalar displacement of the second vector suffices for the implicit function theorem with all components of the first vector free. Shrinking to a generic open patch avoids all collisions, opposite pairs and self-conjugate wave numbers. For example choose the first vector off the diagonal while the second stays on it. All three branch signs, the nonzero vertex, and the frequency gap persist by continuity. Reflection preserves the same properties.

6. **Finite grids.** At fixed n, choose a continuous resonant pair in the patch. Round each component of the first two momenta independently on its own periodic grid, then choose the third by exact closure on that grid. The errors of the first two are at most π/N_a in coordinate a, and the third at most 2π/N_a modulo 2π. Smooth dispersion gives a phase mismatch O(1/N_min). Use exactly the reflected grid triple for the opposite directions. On a full twisted lattice take admissible side lengths, for example multiples of five. Common side lengths are unnecessary for the vector argument. Increasing volume with a fixed active width is insufficient to sample an open d-dimensional patch. The two-dimensional theorem specifically uses two growing axes in an invariant slab. A simultaneous refinement limit could change the vertex or the conditioning and is outside the claim.

7. **Limit argument.** On the patch the Ωᵢ and |G_N| stay bounded away from zero locally at fixed nonzero coupling and fixed n. Thus bounded J_N forces a sum of nonnegative weights to tend to zero, even when a grid exactly hits resonance. The reflected triple handles the other temporal branch at the same grid point. Both diagonal entries of the quadratic in the two-branch basis vanish in the limit. The basis has bounded inverse near each such point. Convergence of symbols on allowed momenta to a continuous real-analytic symbol gives zero on the patch. Uniqueness for real-analytic functions on a connected torus then gives zero everywhere. The proof would also work under convergence along every sequence approaching each chosen point. A merely continuous symbol could vanish on the patch and remain nonzero elsewhere.

## Quantitative finite-range corollary

Fix n, nonzero γ, one stencil, one drive and a small open patch with the properties just established. Suppose the averaged quadratic symbol H_N(k) is a trigonometric polynomial whose frequency support lies in [−R,R]^d for a common integer R. This is a bound on separation of the two factors in the quadratic density. A density supported within radius r of its center may require R=2r. Assume the hypotheses on differentiability, invariance and positive semidefiniteness. Let B_N bound the polarized cubic coefficients on triples of waves of bounded individual amplitude. A fixed bound on the component amplitudes of the two slices suffices, by homogeneity and bounded eigenvectors in the patch.

Choose a small closed Cartesian rectangle inside the generic patch. In each direction choose 2R+1 distinct interior points, distinct modulo 2π. Use their Cartesian product as interpolation nodes. For each first momentum select the other two momenta by the implicit resonance construction. Round the first two as above. The rounded first momenta are again a tensor product when rounding in each coordinate uses the same tie convention. They are distinct for sufficiently large N_min.

At each rounded triple,

    |G_N| Σ Ωᵢ wᵢ = |exp(−iΣθᵢ)−1| |J_N| ≤ C B_N/N_min.

All constants are uniform for this finite node set and its reflected triples. Positivity bounds every wᵢ by C′ B_N/N_min. Reflection gives both temporal weights, so every matrix entry of H_N at each rounded first node has magnitude ≤C″ B_N/N_min. Exact grid hits only strengthen this conclusion.

In each coordinate multiply the Laurent polynomial by exp(iRk) to obtain an ordinary polynomial in exp(ik) of degree at most 2R. The Vandermonde matrices on rounded nodes converge to invertible matrices on distinct limiting nodes. Hence their inverses are bounded for sufficiently large N_min. The tensor-product interpolation inverse has a uniform bound as well. Each Fourier coefficient and the sup norm of the whole two-slice symbol obey

    sup_k ‖H_N(k)‖ ≤ C(R,n,γ,patch,drive,stencil) B_N/N_min.

This does not require a pre-existing limit, nor any bound on the quadratic coefficients independent of the cubic ones. In particular a sequence retaining fixed positive quadratic weight anywhere requires at least linear growth of its cubic bound in the shortest active side. Constants may be very large for high range or a narrow patch. The result is asymptotic and does not give a practical finite-box cutoff. Exponential spatial decay alone does not provide a fixed finite R.

## Separate arithmetic verification

[witness.py](witness.py) does not import or run the R247 scripts. It uses the R258 fixed-point interval arithmetic at 65 decimal places with outward integer operations. Logarithms are enclosed by rational bounds from an atanh series after extracting powers of two. A scalar floating root search supplies bracket centers only. The printed and tuned drives are recomputed separately. Tests cover n=1 through 256 individually, plus 256 subintervals covering the entire closed parameter range K∈[0,K₀/256²] for each dimension and drive. On the weak stencil the positive factor K is taken out of D before testing the remaining factor. K=0 itself is a bounding endpoint, outside the stated finite-n theorem.

This check replaces matrix differentiation by a direct polynomial. For diagonal spatial eigenvalue ℓ(x), define u=2+.04(f₀−ℓ), v=2+.04(f₁−ℓ). Then

    c = 1 + [(uv)²−(u+v)²]/2,
    dc/dx = .04(u+v)(2−uv) dℓ/dx,
    A = u²(v²−1)−2uv+1,       −B = u(v²−1)−v.

Here c is the half trace, A and B the first row of the period transfer. At each bracket endpoint we enclose the sign of the residual. The derivative and nonzero factors are enclosed on the entire bracket.

There is an independent simplification of the temporal vertex at resonance. Write P=X₋₁ for the wave normalized by X₀=1. For the palindromic four-tick drive the lower-left transfer entry equals −B, hence |P|=1. Time reversal about the midpoint of the period gives X_{3−j}=exp(−iθ)P conj(X_j), by equality at j=0,−1 and the recurrence. With W denoting the second wave's previous value, Y₁ its first update, and Z=1+X₁²Y₁, the resonance implies

    S=Z+P²W conj(Z).

The code computes complex products in the basis 1,i sin θ₁. It uses sin θ₃=−2 cos θ₁ sin θ₁ exactly at the root. Thus the bounds for S apply to every resonant root in the bracket, without asserting this simplification away from resonance.

The 2,048 certified brackets give |residual slope|>4.69020, −Re S>.03046, −Im S>.03081, T>.14738, −B>.39209 and both half traces at least .03528 from 0 and −1. The printed half trace minus one at the origin is approximately −7.2738753822871×10⁻¹⁷, strictly negative. Full integer bounds are in witness.json. Divide all scaled numbers by the indicated scale. Run sh replay.sh in this directory using standard Python 3. No finite-volume nonlinear runs were repeated. This is a proof audit and a second arithmetic verification of the continuum resonance witnesses.

# R1111 · Two ways around the stated obstructions, and their costs

I checked [R1104](../../round1104/response/report.md) and [R1105](../../round1105/dynamic/report.md) independently. **Both arguments hold under their hypotheses.** The static inequality can be evaded at one background by moving the target branch above a folded spatial mode. The dynamic identity can be recovered on arbitrary vacuum backgrounds by a particular nonminimal coupling to curvature. Neither mechanism gives the original universal minimally coupled model.

## Static periodic operator

Put h=1 by a choice of units. At zero wave number the constant-in-space block is tM, t=ρ². Its orthogonal complement has separate spatial mean zero in each label. In a direction e, the first derivative of the Bloch operator maps the constant block into the complement, since the sum of each discrete divergence is zero. In particular it produces no first-order splitting, even within a degenerate mass block.

For v of mass eigenvalue μ, let L be the zero-wave-number operator on the complement, b the collection of positive label-diagonal bonds, D the forward difference and J=Dᵀb(ev). Eliminating the first-order correction by a Schur complement gives the coefficient of k² in frequency squared,

    C(v) = ⟨ev,b(ev)⟩ − ⟨J,(L−tμ)⁻¹J⟩.

Inner products average over the spatial cell and sum over labels. If L−tμ is positive, completing the square gives the R1104 minimization. For repeated μ this expression specifies a quadratic form. Summing on any orthonormal basis computes its trace. Individual diagonal entries need not be branch curvatures.

Taking the uncoupled correctors z and testing the correction z⊙v on each basis vector gives spatial cost NA summed over the basis. At every site the summed internal penalty, divided by t, is

    tr[diag(z) M diag(z)] − tr[M diag(z)²] = 0.

Thus Σ tr C ≤ NA. For the neutral block K, evaluating its actual minimizer at zero internal weight gives A≤K−tK′ directly. Since α=tK′/K, the smallest massive coefficient obeys λ≤K[1−Nα/(N−1)]. This uses only the sign of the resolvent on the complementary space. The R1104 spatial gap condition is sufficient. No graph action or sign rule on M’s off-diagonals is needed.

### A positive, static counterexample outside the gap

Consider two labels on a one-dimensional cell of four sites j=0,1,2,3. Use M with diagonal 1/2 and off-diagonal −1/2, t=3, and bonds

    b±(j) = 1 ± .06 [cos(πj/2) + w cos(πj)].

All bonds are positive. Define D(k)zⱼ=zⱼ−exp(ik)zⱼ₊₁ with periodic subscripts. I diagonalized the full eight-by-eight Hermitian matrix

    H(k) = blockdiag[D(k)* b+ D(k), D(k)* b− D(k)] + t M ⊗ I₄,

where each b denotes its diagonal matrix. At w=0 the two target curvatures are .999279481 and 1.003587086. At w=1 they are .997216205 and .989160980. Solving for equality using the signed Schur complement gives w=.5902781943422466. The target branches at k=0 have eigenvalues 0 and 3. The eigenvalues immediately below and above 3 are 1.998328 and 3.985836. The folded pair near 2 places the massive response outside the positive minimization regime. It is well separated from the resonance itself.

For independent verification I used sorted eigenvalues 1 and 4, counting from one, computed F(k)=[λ(k)−λ(0)]/k² and extrapolated [4F(k/2)−F(k)]/3. Here λ denotes an eigenvalue of H.

| k | Neutral F | Massive F | Extrapolated neutral | Extrapolated massive |
|---:|---:|---:|---:|---:|
| .016 | .9985392773 | .9985415917 | .9985605791 | .9985605790 |
| .008 | .9985552536 | .9985558322 | .9985605790 | .9985605793 |
| .004 | .9985592476 | .9985593926 | .9985605787 | .9985605800 |

This supplies equal positive k² coefficients for every spatially constant mass sector at a single background, with α≈.000743012 from a centered t step .0001. The analogous massive logarithmic response is −.02597595. Already at t=3.01 the coefficients are .99856305 and .99847395. Additional folded modes exist below the chosen massive state, and agreement does not extend to them.

**Why the loophole cannot persist on an open interval.** For fixed finite bonds and M the Schur-complement traces are rational functions of t. If all target curvatures equal K on an open nonresonant interval then their summed trace equals NK as a rational identity. Continue that identity to small positive t, where the gap hypothesis holds. Equality forces common correctors, hence K independent of t. So crossing folded levels permits accidental matching but cannot give a responsive common curvature on a range of backgrounds in this fixed finite-cell model.

## Dynamic scalar operator

For canonical radial coordinate r the vacuum equation is r_tt=f²Δr+ff′|∇r|². Its variation gives

    χ_tt − div(f²∇χ) = [2ff′Δr + (ff′)′|∇r|²]χ.

The proposed metric has ds²=−N²dt²+(N/f)²dx² in three spatial dimensions. Write w=f^(3/2)/N, y=wχ, a=w⁻². Multiplying the minimal time equation by w gives the residual

    E = w[∂t(a y_t) − div(af²∇y)].

The first derivatives of χ cancel, fixing w up to normalization. At a point with zero first derivatives of the background the w′ terms cancel by the background equation. Thus E=2ff′χΔr there, exactly R1105's obstruction. For constant f the remaining coefficient is −(1/w)″/(1/w) times (r_t²−f²|∇r|²), forcing N affine for arbitrary data.

### A nonminimal identity on dynamic backgrounds

Allow the radial perturbation to obey (□g−ξR)y=0 with the convention that an expanding spatially flat universe has R=6(ä/a+ȧ²/a²) in proper time. The residual becomes E+ξN²Rχ. Let B=ln(N/f), C=ln N. Direct evaluation of the scalar curvature gives

    N²R = 6(B_tt + 2B_t² − B_t C_t)
           − f²[4ΔB + 2ΔC + 2|∇B|² + 2|∇C|² + 2∇B·∇C].

At the same stationary point this reduces to −2ff′Δr. For f′≠0 cancellation forces ξ=1, distinct from the four-dimensional conformal value 1/6. This pointwise cancellation is necessary but there are still two independent nonlinear conditions.

For r>0 take f=rᵖ, N=rᑫ, s=q−p and m=3p/2−q. On the nonlinear vacuum equation the full residual at ξ=1 is χ times

    T (r_t/r)² + G f² |∇r/r|²,
    T = −m(m+1) + 6s(2s−q−1),
    G = p(2p−1) + m(m+1−p) + 6sp + 4s + 2q − 2(s²+q²+sq).

For p≠0 the sum T+G=p(1+4.5p−5q) forces q=.9p+.2. Then T=(3p²−12p−8)/10. The two exact nonconstant solutions are

    p = 2 ± 2√15/3,     q = 2 ± 3√15/5.

This works for arbitrary smooth on-shell vacuum backgrounds on a nonsingular positive interval. It changes the interpretation of the radial sector. Angular matter can retain R1105's prescribed minimal weights, but a single minimal probe equation still fails. The result gives a geometric law for a distinct gravitational perturbation without new dynamical fields. Curvature coupling is a substantive extra assumption and could introduce growth. No stability claim is made.

### Independent nonlinear check

On a periodic 2π interval take r=1.08−.08 cos x, r_t=.09 sin x, χ=1+.25 sin x+.13(1−cos 3x), χ_t=.07 cos x. Use the three-point centered Laplacian in the nonlinear acceleration A(r)=rᵖΔ[r^(p+1)/(p+1)]. Perturb r by ±δχ, computing χ_tt by centered differences at δ=.0002 and δ/2 followed by Richardson extrapolation. Form y, y_t and y_tt by the chain rule. Independently evaluate the metric operator via centered spatial derivatives and the displayed curvature via centered differences of B and C. This discretization differs from the flux implementation in R1105.

| Grid | max abs E, positive root | max abs corrected, positive root | max abs corrected, negative root | corrected control p=q=2 |
|---:|---:|---:|---:|---:|
| 64 | 3.11065 | .00561647 | .000011409 | .00263757 |
| 128 | 3.11999 | .00141506 | .000002884 | .00281252 |
| 256 | 3.12263 | .00035445 | .000000730 | .00285667 |
| 512 | 3.12316 | .00008862 | .000000246 | .00286775 |

The cancellation is specific to the exponents. At 1024 grid points the negative-root residual rises to 5.04×10⁻⁷ as subtraction errors enter the differentiated acceleration. The positive root continues to converge to 2.27×10⁻⁵. The analytic coefficient identities, independently checked by direct nonlinear perturbation, are the basis for the all-background claim.

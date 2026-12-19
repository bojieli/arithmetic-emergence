# Radiation and recoil require stress from the tensor field

**In the continuum, the cubic gauge constraint closes for time-dependent waves when both matter and the tensor carry stress. At finite spacing the proposed discretization still fails.** Across 192 signed Fourier tests the largest normalized divergence fell from 0.174 with recoil alone to 2.23×10⁻¹⁶ with both additional vertices. Omitting either vertex or one of the matter sidebands left a nonzero defect in every continuum test.

On the five-state lattice, centering the source at the correct time for each tensor component reduced the worst defect to 1.11×10⁻⁵ at ε=1/128. It decreased by about four on each doubling of resolution. That is evidence for a consistent smooth limit in the tested channels. Exact constraint preservation by the microscopic rule remains unestablished.

We **supplied** the minimally coupled matter and Einstein actions. Their continuum cancellation is a check of the physical mechanism and the implementation. It does not derive gravity from counter arithmetic. The new calculation asks whether this local continuum mechanism works with the R283 off-shell scalar vertex and the R263 tensor dispersion, including tensor radiation and opposite temporal signs, where the stationary R299 correction failed.

## 1. Which terms must balance?

Use signature (−,+,+,+), covariant Fourier momenta and dimensionless coupling g. Write the spacetime metric as γ=η+g h with h=g h₁+g³ h₃+…, and the scalar as ψ=ψ₀+g²ψ₂+…. In this convention a unit initial scalar drives the leading tensor at order g. Free tensor radiation is admitted at that same order. Use the equations

    2 √(−γ) G^{μν}(γ) = g² τ^{μν}(γ,ψ),

where √(−γ) denotes the square root of minus the metric determinant, G is the Einstein tensor and τ is the contravariant matter stress density obtained by variation of

    S_m = −∫ √(−γ) [γ^{μν} ∂μψ* ∂νψ + m² |ψ|²].

The stress convention uses one metric derivative of this action. The tensor kinetic normalization is chosen so that the linear equation is precisely the R263 continuum symbol. Write E₁ and E₂ for the linear and quadratic coefficients of 2√(−γ)G. The leading reduced equation is E₁(h₁)=T₀. At the next order

    E₁(h₃)= R + M + B,
    R = variation of the flat matter stress caused by ψ₂,
    M = variation of the matter stress with respect to metric, at fixed ψ₀,
    B = −E₂(h₁,h₁).

Each symbol here denotes the selected Fourier coefficient, including both orderings of a cross term. The density convention matters. In a covariant divergence the contracted connection term is absorbed by √(−γ). The scalar equation and the contracted Bianchi identity then give

    ∂μ(R+M)^{μν} = −Γ₁^ν_{αβ} T₀^{αβ},
    ∂μ B^{μν}    = +Γ₁^ν_{αβ} E₁^{αβ}.

Thus both terms are needed at transfers where the connection contracts nontrivially with matter stress. The sign and size of the two residuals can be checked independently, before summing them. No transverse projection has been used.

## 2. Which amplitudes are measured?

For signed scalar momenta p,q with p²=q²=−m², put S=p−q. In frequency units the flat vertex and trace-reversed solution are

    T(p,q)^{μν} = [p^μ q^ν + q^μ p^ν − η^{μν}(p·q + m²)]/2,
    h_S,μν = [T_μν − η_μν tr(T)/2]/S².

The Fourier kernel T is also defined off shell. In the radiation experiment, add an independent transverse traceless tensor h_K at a null K and measure the coefficient at P=S+K. The matter must respond on **both** scalar legs. The two contributions to R are

    T(p+K,q) [h_K:T(p,p+K)] / [(p+K)²+m²],
    T(p,q−K) [h_K:T(q−K,q)] / [(q−K)²+m²].

These are particular solutions of the scalar equation obtained by varying the same vertex in the opposite direction. Free homogeneous sideband data contribute separately conserved free products at their own frequencies. Resonant denominators require another treatment.

In the two-source experiment use a second distinguishable scalar pair to produce K, its field h_K and its stress. Add recoil and metric variations on that pair driven by h_S. In both experiments B includes the cross term between h_S and h_K. The measured object is a nonzero mixed coefficient, with no division by P². We do not remove the periodic mean or claim that these amplitudes alone form consistent initial data for a whole periodic universe.

For explicit formulas, with h=h_K, X^{μν}=p^{(μ}q^{ν)}, and parentheses denoting averaging,

    M^{μν} = tr(h) T^{μν}/2 − h^μ_α X^{αν} − h^ν_α X^{μα}
            + h^{μν}(p·q+m²)/2 + η^{μν} h^{αβ}p_α q_β/2.

For B the computation uses the cubic term in the local Einstein action after dropping its boundary term,

    √(−γ) γ^{ij} (Γ^r_{is} Γ^s_{jr} − Γ^r_{ij} Γ^s_{rs}).

Insert h_S, h_K and a symmetric test field at −P. Twice the coefficient linear in each field, differentiated with respect to the test field, gives B. Off-diagonal basis amplitudes require dividing by two because the packed field varies both symmetric entries. This is an action derivative, independent of the two divergence identities above.

The continuum check in continuum.py instead constructs the quadratic Ricci tensor from the connection, then expands the metric contractions and determinant. Across the signed panel the largest discrepancy in these tensor and divergence checks was below 7.92×10⁻¹⁶. On additional random fields the direct and action calculations agreed within 5.97×10⁻¹⁶. Cyclically exchanging the test field with a source changed the trilinear action by at most 3.89×10⁻¹⁶. An independent mixed finite difference of S_m agreed with the matter contact within 1.11×10⁻¹⁰.

## 3. Transferring the mechanism to the lattice

Set H=.8ε and h=.2ε for time block and spatial step. Physical spatial momenta in cases.py are multiplied by the limiting speed c. A covector p is represented by phases (H p₀, h pᵢ/c). Let f be the R263 polynomial, D=f(0)/.32, κ=.20890894205034952 and c²=D(1+κ). For a charged lowest band the continuum mass squared is Dκ times the short XY gap at the origin. The neutral mass is zero. A cell vector uses the smooth gauge with site-zero component real and positive.

The lattice uses the R250 free frequencies, R263 orthonormal staggered covector, and the R268 spatial improvement and whole-vertex squared five-site averages. The off-shell matter response follows the R283 action. For temporal phase H p₀, the exact scalar inverse is

    [sin θ/θ] · 2[cos(H p₀)−cos θ]/H²,

where θ is the free positive angle at the specified spatial momentum. The two complex coefficients that interpolate a frequency from the ±θ modes are fixed by matching the two samples at blocks 0 and 1. In a bilinear product one uses conjugated weights for the second scalar. Mixed 0i components carry their half-block phase. These steps also handle sidebands that change the magnitude of the spatial momentum.

The two additional action terms use centered differences at a common site with symbols sin(H p₀)/H and c sin(h pᵢ/c)/h. An off-diagonal tensor on half offsets is averaged to this site using the two corresponding cosine half-angle factors. The adjoint average maps the variation back to the tensor sites. The scalar metric variation includes the cell overlap. All three legs of the cubic tensor action are treated symmetrically. Locality here refers to these new operations in canonical tensor and continuum matter variables. The prior magnetic band projections, frequency-dependent index conversion and the full scalar vertex do not thereby become finite-range microscopic operations.

The first two off-shell extensions in protocol.md were the original forward interpolation and its average with backward interpolation. They coincide for all free on-shell pairs. The initial results motivated the separately frozen centering.md follow-up. In this third version the average is used for integer-time entries 00 and ij only. The mixed 0i entries are already centered by the forward pair at n and n+1, about n+½. A backward pair is centered about n−½. Using its average without respecting the placement introduces a first-order phase mismatch. All versions use their respective adjoints for matter recoil.

## 4. Results

For each of two spatial geometries, three choices of scalar harmonic and four combinations of scalar time signs we test two signs and two polarizations of incident radiation. This gives 96 radiation cases. Another 96 cases use two distinguishable scalar pairs with every temporal sign choice. No denominator fell below the 10⁻⁸ exclusion threshold. The smallest absolute denominator on the entire grid was .009685.

The reported defect is

    ‖d_μ (R+M+B)^{μν}‖₂ / [‖d‖₂ (‖R‖_F + ‖M‖_F + ‖B‖_F)],

where d is the output staggered covector or the continuum P. The same denominator is used when dropping contributions. In the continuum the largest values were .17406 for recoil alone, .13642 for recoil plus metric variation, .16337 for recoil plus tensor stress and .10398 when omitting the second recoil sideband. With all components the maximum was 2.23×10⁻¹⁶.

At ε=1/128 the worst defect was .000939 for the forward interpolation, .000462 for averaging all components, and .0000111 for the staggering-aware version. The latter's refinement behavior is particularly clear.

| ε | Radiation maximum | Two-source maximum |
|---|---:|---:|
| 1/16 | 3.65×10⁻⁴ | 7.08×10⁻⁴ |
| 1/32 | 9.13×10⁻⁵ | 1.77×10⁻⁴ |
| 1/64 | 2.28×10⁻⁵ | 4.43×10⁻⁵ |
| 1/128 | 5.70×10⁻⁶ | 1.11×10⁻⁵ |

These are fixed physical momenta in the smooth channel. This is a cubic Fourier consistency test. We have not integrated the new nonlinear lattice action over long times or tested constraint accumulation, high-momentum aliases, shock formation, zero-transfer data or nonlinear stability.

## 5. A restricted obstruction to exact cancellation

For any chosen transfer define the four-vectors a=d·M, b=d·B and v=d·R. Real amplitude coefficients can cancel the defect only when −v belongs to the real span of a and b. The orthogonal residual after a two-parameter least-squares fit measures the distance to this span. This condition does not require one universal coefficient across multiple experiments. It applies even when both coefficients are allowed to vary by case.

In the first geometry take a neutral mixed-sign pair, positive-frequency radiation and plus polarization. For the forward interpolation the contact and tensor divergences are real while the recoil divergence has an imaginary part. Its normalized magnitude alone is .004427 at ε=1/4. Staggering-aware centering removes this imaginary obstruction to rounding. The remaining four-vector still fails the span test. The minimum normalized residual is .001202 at ε=1/4 and 1.265×10⁻⁶ at ε=1/128. At the continuum point the unique fitted coefficients are both one with residual 2.12×10⁻¹⁷.

Thus adjusting the strengths of these two discretized vertices cannot enforce exact closure on even this single test at the sampled finite spacings. This numerical obstruction concerns the specified stencils. It leaves open other gauge transformations, vertex shapes, and auxiliary variables.

## Replay

Run `sh replay.sh` in this directory. Standard Python and system LAPACK are required. The code reads R250/stress/core.py and its eigensolver without changing them. cases.py and protocol.md fix the original panel. centering.md records the additional test. rows.txt contains all results, summary.txt the extrema, independent.txt the action checks and rank.txt the span test. In those files n=0 denotes continuum and n>0 gives ε=1/n. The center labels 0,1,2 refer respectively to forward, fully averaged and staggering-aware time interpolation. Floating-point output checksums are platform-dependent.

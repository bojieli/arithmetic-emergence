# Independent review and an exact static single-pair extension

The arbitrary-shape estimate in bound.md is valid. The crucial inequality uses the triangle inequality on the momentum torus before Cauchy–Schwarz, so the d=4 case has no logarithmic loss. In the neutral comparison the minimizing field needs finite Dirichlet energy. Requiring a square-summable field itself would incorrectly exclude the three-dimensional Coulomb tail.

There is a stronger static comparison using the full R372 Hamiltonian. It uses no truncation of F in the trial energy. It constrains the counter support at one instant and fixes the free positive-frequency action in that pair. The dynamics can leave this family. Therefore the comparison alone cannot establish persistence, spontaneous formation or dynamical dimensional selection.

## Free charged dispersion

Use counter average as the inner product on each site, and let M_r denote M on the character r. Let Ω=(M_r+G)^(1/2), r=1 or 2. Group sites as x=5n+a with n in the integer lattice and a in {0,…,4}^d. Write K for cell momentum in the principal zone and k=K/5. After a diagonal change of phase within each fiber, each unit translation has the form exp(i k_j) U_j with U_j⁵=I. The discrete magnetic phase is included in U_j. No joint eigenbasis for all U_j is assumed.

The one-axis difference M_j(k)−M_j(0) has operator norm at most |D(k)−1|/4, using the signed displacements in band_certificate.py. This independently written certificate gives |D−1|≤3G on |k|≤π/5 by rational Bernstein coefficients. audit.py also verifies the polynomial factorization of M independently at 17 rational points, sufficient for degree 16, and checks both Bernstein intervals. In the physical Bloch gauge let g(K)=Σ G(K_j/5). Then

    Ω(0)² + g(K) I/4 ≤ Ω(K)² ≤ Ω(0)² + 7 g(K) I/4,
    g(K) ≥ 4 |K|²/(25π²).

The last inequality follows from sin(|K_j|/2) ≥ |K_j|/π. Positivity of the signed stencil and the nontrivial commutator in the twisted plane give a strictly positive minimum eigenfrequency m of Ω(0). A zero mode would have to be fixed by every unit translation, contradicting that commutator. Compactness bounds Ω from above. The inequalities imply Ω(K)−m I ≥ c |K|² I for some c>0. For a fixed ground vector v of Ω(0), the expectation of Ω(K)−m is O(|K|²) by concavity of the square root applied to the spectral measure of Ω(K)². The lower bound holds in either gauge, and the upper trial uses v in the physical Bloch gauge.

## Exact energy identity at one time

Use real fields q=S+χ and p with S the counter average. Write

    χ = (u e^{irθ} + conjugate)/√2,
    p = (−i Ωu e^{irθ} + conjugate)/√2,
    ψ=Ω^(1/2)u,   N=||ψ||²,   A=〈ψ,(Ω−m)ψ〉.

Here θ=2πz/5. The free charged energy is 〈u,Ω²u〉=mN+A. A neutral momentum would add a nonnegative term. Let f(S)=S+S²/2 and F(q)=q+q²/2. In F the neutral component is f(S)+|u|²/2, the original character pair has amplitude u+Su, and a separate doubled pair comes from χ²/2. They are orthogonal because r,−r,2r,−2r are distinct modulo five. With J=Re(conjugate(u) M_r u) evaluated site by site, direct expansion gives

    H−mN = A + 〈S,GS〉/2 + 〈S,J〉
              + 〈f(S)+|u|²/2, M_0 [f(S)+|u|²/2]〉/2
              + 〈Su, M_r Su〉/2
              + 〈u², M_{2r} u²〉/16.

Indeed the doubled pair has complex amplitude u²/(2√2) in the original normalization. All three terms in the second through fourth lines are nonnegative. The identity holds on finite-support trials and extends by finite-energy approximation. Assume S tends to zero at infinity, is bounded, and has finite G form. The normalization N is a constraint, not an exact conserved charge of the nonlinear motion.

## All shapes in d≥4

In cell coordinates G acts as g(K)I. Its zeros at several fine-grid momenta become the single cell momentum K=0 with a finite multiplicity. Completing the square against the real source J or using weighted Cauchy–Schwarz gives

    H−mN ≥ A − B/2,   B=∫ ||Ĵ(K)||²/g(K) dK.

Use normalized Haar measure and the fixed site residue basis before taking pointwise products. The inverse is interpreted on the homogeneous energy space with vacuum fixed at infinity. For example one can first use finite-support S, then approximate a decaying S by clipping its values toward zero by ε and passing to the limit. This approximation has finite support, converges in the G form by domination of differences on each residue sublattice, and converges in pairing with J since J is summable.

Both u and M_r u are bounded fiber multipliers of ψ. Define T(K)=∫_{|P|≥|K|/2} ||ψ̂(P)||² dP. For the componentwise product of two such fields, its Fourier norm in residue space is at most the integral of the product of their Fourier norms. For each P either |P| or |P−K| is at least |K|/2, with torus distances understood. Splitting these regions and applying Cauchy–Schwarz bounds that integral by C √(N T(K)). Real part takes the average of a quantity at K and its conjugate at −K and obeys the same bound. Consequently

    B ≤ C N ∫ ||ψ̂(P)||² [∫_{|K|≤2|P|} |K|⁻² dK] dP
      ≤ C_d N ∫ ||ψ̂(P)||² |P|^(d−2) dP
      ≤ C'_d N A.

The final inequality uses d≥4 and the compact zone. Thus H−mN≥(1−C'_d N/2)A. This proof retains every residue component, including the short-wavelength ones. It requires neither an approximate continuous phase symmetry nor small S. It does require the specified trial family. A superposition of the two different charged pairs can have additional cubic terms.

## Broad negative trials in d=3

Use a normalized smooth Fourier bump supported in |K|≤1/R times the physical-gauge vector v, with total squared norm N. Then A≤C N/R². Transforming back to the fixed residue basis introduces only the smooth phases exp(±i K·a/5). On the bump the positive gap makes Ω^(−1/2) smooth. Fourier inversion and differentiation give

    ||u||∞ ≤ C √N R^(−3/2),   ||u||₂ ≤ C √N,
    Σ_{n,a} |n|² |u_a(n)|² ≤ C N R².

Also Σ J=〈u,M_r u〉≥c₀ N, since M_r(0) is positive and the support shrinks. Cauchy–Schwarz and the preceding position bound give Σ_{|n|>LR,a}|J_a(n)|≤ C N/L. Choose a fixed large L and a smooth nonnegative cutoff η with values in [0,1], one up to radius L and zero past 2L. Set S(5n+a)=−b (N/R) η(n/R). Then 〈S,J〉≤−b c₀ N²/(2R).

The S gradient and the M_0 form of f(S) cost at most C_L b² N²/R for sufficiently large R. Indeed a bounded shift of the slowly varying S changes it by O_L(bN/R²) on O_L(R³) sites, and f has bounded derivative on this small range. The M_0 contribution of |u|² and the doubled character energy are O(N²/R³) by boundedness of M and the supremum estimate on u. The neutral cross term is absorbed by twice the sum of the separate nonnegative forms. The Su form costs O(b² N³/R²). Therefore

    H−mN ≤ C N/R² + (C_L b²−b c₀/2)N²/R
                       + O(N²/R³ + b²N³/R²).

Choose b>0 sufficiently small, then R sufficiently large at each fixed N>0. The resulting excess is negative. The neutral trial uses a compact smooth cutoff and does not impose the exact static minimizing field. This is a trial-state comparison. It leaves existence of a stationary minimizer, its orbital stability, and a dynamical constraint fixing N unresolved.

## Multiple charged pairs and arbitrary real momenta

A second estimate removes the single-pair restriction from the upper bound. For the full charged subspace write q=S+χ with zero counter mean for χ and charged momentum π. Let Ω be the direct sum of charged frequency operators, m the minimum charged gap, and P the counter average. Take

    U=Ω^(1/2)χ,   V=Ω^(−1/2)π,
    N=(||U||²+||V||²)/2,
    A=[〈U,(Ω−m)U〉+〈V,(Ω−m)V〉]/2.

This includes arbitrary real phases. The free charged energy equals mN+A. Dropping the nonnegative M square of f(S)+Sχ+χ²/2, using P Mχ=0 and dropping any neutral kinetic energy, gives the exact lower bound

    H−mN ≥ A + 〈S,GS〉/2 + 〈S, P(χ Mχ)〉 + 〈χ²,Mχ〉/2.

The same cell momentum estimate applies to products in the full finite fiber with a constant depending on normalization. For d≥4,

    ||G^(−1/2) P(χ Mχ)||² ≤ C N A,
    ||G^(−1/2) χ²||² ≤ C N A.

The operators producing χ and Mχ from U are bounded fiber multipliers. P is a fixed bounded map on each fiber. Also ||G^(1/2) Mχ||² ≤ C A because g(K) ≤ C |K|². Apply weighted Cauchy–Schwarz to the cubic term, and bound the two S terms together as before. The result is

    H−mN ≥ (1 − C₁ √N − C₂ N) A.

This treats simultaneous populations, arbitrary real momenta and the common free threshold. If the reference uses different thresholds for different sectors, a corresponding coercive A must be checked. The stronger inequality does not supply a conservation law for N along nonlinear evolution. The three-dimensional negative trial above uses the lowest charged pair and already belongs to this larger class.

## Independent checks

identity.py compares direct position-space evaluation of the full potential and gradient energies with the single-pair decomposition using complex shifts. Six deterministic random trials on side-35 tori in dimensions two and three and a side-20 torus in dimension four reproduce the same energy to relative discrepancies below 3.4×10⁻¹⁶. The momentum energy is identical on both sides and omitted. See identity.txt. This is a normalization and algebra check only. audit.txt records a separate charged-dispersion sampling check and band_certificate.txt the degree-28 exact certificate.

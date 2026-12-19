# R956 · Nonlinear energy transmission and the vacuum scale

**The R949 limiting cone survives finite-amplitude differences in the actual onsite quartic, provided both fields grow more slowly than 1/h in maximum magnitude.** Three-dimensional total energy bounded in physical units supplies this condition with a bounded vacuum at infinity. Pointwise amplitudes may then grow like 1/√h, and no small-amplitude or single-sign approximation is required.

**Total energy alone fails without controlling the vacuum.** Every uniform X=K/h has exactly zero energy. At K=10 the same balanced 125-label medium transmits a finite smooth pulse at limiting speed .963177, far above .712768. The construction below uses initial total energy O(1) and pulse amplitude independent of h. Derivation and numerical corrector checks (`check.txt`) are distinct from a direct three-dimensional evolution.

[Protocol](protocol.md). This uses the three-dimensional, continuous-time lattice and fixed positive separable stiffness of [R949](../../round949/oblique/report.md). Its upper bound inherits the numerical scalar premise of R942 unless independently certified. The fast-background counterexample has an analytical lower bound independent of that premise. The conclusion excludes changes in the gradient law such as R708 and says nothing about signal cones for the transverse ternary construction.

## Exact difference of two nonlinear histories

Let X,Y be real solutions in the same **prescribed** medium. Let B_i take the unscaled forward difference multiplied by √b, and L=Σ B_i* B_i. With fixed label count N the equations and physical energy are

    X_tt + L X/h² + F(X) = 0,    F(X) = X ⊙ M(X²)/2,
    E = h³/N Σ_sites [ |X_t|²/2 + Σ_i |B_i X|²/(2h²) + (X²)ᵀM(X²)/8 ].

Squares inside F and the potential are componentwise. M is the right-hop graph Laplacian divided by eight. For the actual N=125 sector its diagonal is 1/2 and its row absolute sum is one. The same proof works for a fixed larger graph with corresponding constants if the spatial premise holds. No pin, damping, or drive is used.

Put W=X−Y. The exact force difference is H(t,x)W with

    H = ∫₀¹ [diag(Z) M diag(Z) + diag(M Z²)/2] dλ,   Z=Y+λW.

For A_h the maximum absolute component of both solutions over the test window, ‖H‖≤(‖M‖₂+‖M‖∞/2) A_h². H may be indefinite. Take a_h=1+A_h. Use the norm of the state

    ψ = (W_t, B_i W/h, a_h W)

with all components measured in spatial ℓ² including h³/N. Its square controls kinetic and gradient differences and an amplitude term. A difference of the two physical energies would permit cancellations. In scaled time s=t/h the free generator is the spatial skew generator of R949 with a spectator zero block. The two extra onsite entries are −h H/a_h and h a_h, bounded by O(h a_h) in operator norm. Including the amplitude component at this scale is essential. Using W with unit weight alone could produce an order-one term when A_h≈1/√h.

Let C denote the R949 cap for the chosen profile. For the shrinking balanced tour C=.712768190 to the displayed precision. Given ε>0 the R949 proof gives a fixed dimensionless interval T and a sufficiently small fixed exponential tilt κ in direction ξ. The free weighted flow has norm ≤exp[κ T(C+ε/2)] on each such interval. The onsite terms commute with the tilt. By Duhamel on T, their additional norm cost is O_T(h a_h) uniformly in the interval start time. Thus if h a_h→0, iteration and a bounded last interval give

    ‖ψ(t)‖_{ξ·x≥R} ≤ Kε exp{−κ[R−(C+ε)t]/h} ‖ψ(0)‖

for initial differences supported in ξ·x≤0. Spatial edges are located at their midpoints. A half-step displacement of support changes only the prefactor. Equivalently a spatially extended launch can be bounded using its initially weighted norm. The argument handles any sequences of time windows with the stated supremum control. It also works with an integrated perturbation bound on each scaled interval. No temporal regularity of H beyond the evolution requirement enters.

For finite initial size growing at most polynomially in 1/h and fixed positive excess distance this yields vanishing kinetic, gradient and amplitude differences, even pointwise by the h^(−3/2) inverse bound. The quartic difference vector X²−Y² is controlled by 2 A_h |W|. Onsite potential square-root variables are therefore controlled too. This estimate concerns influence on the given backgrounds. It does not bound their separate pre-existing energies in the exterior. At fixed spacing the differential equations still produce arbitrarily early small tails. The result bounds macroscopic energy transmission, with no assertion of exact finite support.

## Physical energy, the anchor and concentration

Assume on the infinite cubic lattice each component differs from a spatial constant ρ_g by an element of the homogeneous gradient space obtained by completing finitely supported fields. This fixes the additive constant. With finite total energy a common sign vacuum ρ_g=s_g ρ is the usual choice. For a scalar sequence z in this space, Fourier inversion and Cauchy give

    |z_j|² ≤ G₃ Σ_{x,i} |z_{x+i}−z_x|²,
    G₃ = ∫_{[−π,π]³} [4 Σ_i sin²(q_i/2)]^(−1) d³q/(2π)³ < ∞.

The inverse-square singularity is integrable in three dimensions. Nonnegativity of the actual quartic then gives at all times

    max |X| ≤ max |ρ_g| + √[2 G₃ N E_X / (h b_min)].

For compatible finite-energy solutions the anchor at infinity persists on every finite time interval since integrating the velocity changes the field by an ℓ² sequence at fixed h. Energy conservation and the discrete gradient estimate do the work. Uniformly bounded physical energy and bounded anchor suffice. More generally **h E_X→0 and h max |ρ_g|→0**, and the same for Y, are sufficient. This includes h-dependent energy growth below order 1/h. A fixed periodic physical box has the analogous estimate after subtracting the spatial mean via the zero-mode-deleted Fourier sum. Its mean must be controlled separately, for example by its initial value and the integrated kinetic bound on fixed time intervals. A bound on average energy density in an arbitrarily expanding domain does not supply the total-energy hypothesis. For a periodic medium the cone applies before wraparound or with periodic images accounted for.

This is a condition on the **discrete physical energies**, including the microscopic gradients. A bound on a limiting continuum profile without a uniformly controlled discretization need not constrain concentrations. In continuum 3D the homogeneous energy space has no point-evaluation bound. On the mesh the 1/√h growth is actually realized. Excite only label zero at the origin above vacuum one, normalizing the six incident bonds to total gradient energy one. The excess is proportional to 1/√h, and the onsite quartic contribution is O(h). In the spike check (`spike.txt`), at h=1/4096 the excess is 457.26 while h times the excess is .11164. The scaled Hessian h²‖F′‖ is .00939 and decreases linearly at small h.

There is no coercive quartic along a sign ray. A vacuum-scale spike of height K/h on a single site aligned with the sign ray costs O(1/h) in gradients and zero local potential. This reaches the threshold of the sufficient estimate. Such a single spike does not by itself demonstrate faster macroscopic transport. The following example changes the anchor instead.

## A zero-energy background with faster finite pulses

Fix the balanced tour with side n=125 on each axis for every h. Set Y=(K/h)1 with fixed K>0. For Z=X−Y the equation is exactly

    Z_tt + (L+K²M)Z/h² + (K/h) Q₂(Z) + F(Z) = 0,
    Q₂(Z) = Z ⊙ M Z + M(Z²)/2.

The graph and spatial operators now enter at the same microscopic order. On the periodic cell define D=L+K²M at zero Bloch phase. Its kernel consists of constants only, by positivity and connectivity. Let a_i be the forward coefficient, a_i⁻ its previous value, d_i=a_i−a_i⁻, and χ_i the mean-zero solution of Dχ_i=d_i. The solution depends only on i and the internal label. With cell-and-label averaging ⟨·⟩,

    c_K² = ⟨a_i⟩ − ⟨d_i χ_i⟩.

The arithmetic mean A=.9495 is constant over labels on every bond. Hence d_i is orthogonal to all spatially varying, internally constant fields. Discarding the positive spatial term in the variational formula for D⁻¹ gives

    A − ⟨d_i²⟩/(K² μ_gap) ≤ c_K² ≤ A.

Even a crude rigorous gap estimate suffices. Every label pair is linked by a word of length at most 12 in X and Y and their inverses. First set the two abelian coordinates with at most four letters. A central discrepancy modulo five is corrected by at most two four-letter commutators. For a fixed right multiplier, average over starting labels and telescope on that word. Squared differences cost at most 12² times the sum of the two positive-generator mean squared differences. Averaging the multiplier gives twice the variance. Thus μ_gap≥1/(4·12²) for M=L_graph/8. With ⟨d_i²⟩≤(2.1025−.2025)² even this bound at K=100 gives c_K≥.861. This suffices to disprove the balanced energy-only cap. A tighter elementary check uses the exact graph distances from the identity. Counts by distance 0 through 6 are (1,4,12,32,62,12,2), so the mean squared length is 13.632. Randomize equally between a shortest-word routing and its image under the generator-exchange automorphism (x,y,z)↦(y,x,xy−z). In the telescoping bound the two generator costs then each receive half the mean squared length. This yields μ_gap≥1/(2·13.632) and c_10≥.8247 from the table. The measured graph gap .1291940014 and ⟨d_i²⟩=.987905888 give c_10≥.93436.

| K=hρ | Computed c_K |
|---:|---:|
| .01 | .713002 |
| .10 | .722027 |
| 1 | .812079 |
| 5 | .939398 |
| 10 | .963177 |
| 100 | .974296 |
| ∞ | √A=.974423 |

Cell results (`check.txt`). The large mass locks labels together and prevents the separate spatial relaxations giving the original harmonic speed. These backgrounds can be related by a rescaling of field and units, but the dimensionless product hρ remains fixed under that simultaneous scaling. They are a distinct refinement sequence.

### Constructing a finite disturbance

Let u be any fixed smooth compact-data solution of u_tt=c_K² Δu. Write y=x/h for the periodic fast coordinate and use labelwise multiplication. Define the slow differential operators acting on functions of y and x by

    G_i f = a_i(y) f(y+i,x) − a_i⁻(y) f(y−i,x),
    A_i = (a_i+a_i⁻)/2.

Use the approximate perturbation

    Z_app = u + h z₁ + h² z₂,     z₁ = Σ_j χ_j(y) ∂_j u,
    D z₂ = Σ_i [ A_i ∂_ii u + G_i ∂_i z₁ ] − u_tt − 2K u M z₁.

The second equation uses the mean-zero inverse at each macroscopic point. It is solvable because ⟨G_i χ_j⟩=−⟨d_i χ_j⟩, which vanishes for i≠j by longitudinal separation, and the graph term has zero mean. Taylor expansion of L/h² gives the first order term −Σ_i G_i ∂_i/h and the second derivative coefficient −A_i on a slow scalar. The h⁻¹ terms cancel by the first corrector. The quadratic term contributes 2K u M z₁ at order one, while F(u)=0. Thus z₂ cancels the entire order-one residual. Fixed cell size and smooth compact data give residual O(h) in physical ℓ² uniformly over fixed times. Both corrections are local in the slow data, preserving the initial support up to edge endpoints.

Take the exact nonlinear initial perturbation and velocity equal to these approximate initial data. Its physical energy is bounded uniformly in h. Gradients and velocities are O(1), and the nonconstant-label part of Z_app is O(h), so the nonconstant-label part of X² is O(1) on a bounded region. The background contribution vanishes exactly.

### Controlling nonlinear error

For e=Z−Z_app let P⊥ subtract the label average at each site. Let B denote the norm combining e_t, e, B_i e/h and K M^(1/2)e/h in physical ℓ² (here B is a scalar norm). The graph gap controls ‖P⊥ e‖₂≤const·h B. The preceding Fourier bound gives ‖e‖∞≤const·h^(−1/2) B. Also Z_app has bounded maximum and ‖P⊥ Z_app‖∞=O(h).

The bilinear polarization of Q₂ vanishes on two internally constant arguments. Therefore the difference of the two quadratic forces divided by h is bounded in ℓ² by

    const · [ ‖P⊥ e‖₂/h + ‖e‖₂ + ‖e‖∞ ‖P⊥ e‖₂/h ]
    ≤ const · (1+‖e‖∞) B.

The cubic difference costs at most const·(1+‖e‖∞²) B. Testing the error equation against e_t cancels the full stiff linear part. On the bootstrap interval ‖e‖∞≤1 this yields B′≤const·(B+h), with zero initial error. Hence B≤const_T h and ‖e‖∞≤const_T √h, closing the bootstrap for each fixed T. No smallness of the prepared macroscopic pulse was assumed. This establishes finite-amplitude transmission and avoids inference from an infinitesimal derivative alone.

Choose a smooth bump supported in −d<x₁<0, multiply by a transverse cutoff equal to one on a disk of radius larger than c_K T plus a margin, and give it velocity −c_K ∂₁u. The continuum limit is an exact right-moving pulse in the smaller central cylinder by the ordinary wave equation's domain of dependence. Choose d<(c_K−.712769)T. A nonzero amount of kinetic energy then lies strictly outside the old cone at T, also in the nonlinear lattice for sufficiently small h by the error bound. Polynomial changes of initial norm cannot explain that by an exponentially small tail.

### Independent consistency test

[check.py](check.py) solves the correctors using the actual tour and internal graph. As a local substitution check it evaluates the full equation on the corrected axial wave u=1.1 cos(x−c_K t) at phase .77, K=10. RMS residual over layer and label is .002241 at h=.02, .001118 at .01 and .0001395 at .00125. Halving h asymptotically halves the residual. The sinusoidal test checks the expansion and the nonlinear cancellation. Compact support and finite energy concern the analytical pulse construction above.

Run `sh replay.sh` locally with the R408 Python environment. No remote data or changes to the evolution code are needed.

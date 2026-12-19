# Which exactly conserved scalar functions can this recurrence have?

## Statement and scope

On any finite graph, write the two consecutive real field slices as (q,p). Let T(q,p)=(g(q)−p,q), with

    g(q) = 2q + h²[Lq + F(q)]
    F(x) = x[−1 + .1 log(max(x²,10⁻¹⁰⁰))].

The nonlinear force acts separately on each scalar entry and L is a fixed linear spatial operator.

**Proposition 1.** If h is nonzero, every rational function I(q,p) conserved by one application of T for all real states where it is defined is constant. This includes all finite-degree polynomials. The same conclusion holds without the logarithm floor wherever the map is defined.

The argument concerns universal first integrals of the exact real recurrence. It cannot exclude a conservation law confined to one trajectory or a special family of states. It leaves nonrational energy functions, approximate invariants, continuum limits and symplectic two-forms open. An implementation with a finite set of floating-point states has different mathematics.

## Proof for one step

Take a region where every coordinate qᵢ is positive and above 10⁻⁵⁰. In that region

    g(q)=Aq + β q ⊙ log q,   A=(2−h²)Id+h²L,   β=.2h².

The symbol ⊙ denotes componentwise multiplication. If a polynomial P(q,p,z) satisfies P(q,p,log q)=0 on any nonempty open set of such states, it vanishes identically. To see this, write qᵢ=exp(tᵢ). The expression becomes a finite sum of exp(k·t) times polynomials in t and p. A real analytic identity on an open set extends to all real t and p. In the first coordinate divide by the largest occurring exponential and let that coordinate tend to positive infinity. The leading polynomial in that coordinate must tend to zero because the remaining exponentials decay faster than any polynomial. The polynomial must vanish identically for each fixed value of the other coordinates. Remove that exponent and repeat, then apply the argument to each remaining coordinate. Every polynomial coefficient is zero.

Write I=N/D with nonzero polynomial denominator. Cross multiply I(T(q,p))=I(q,p) and apply the identity just proved. It follows that

    I(Aq+βq⊙z−p,q) = I(q,p)

as an identity of rational functions for arbitrary formal z. The initial open set can be chosen to avoid both denominator zero sets since T has continuous inverse (u,v)↦(v,g(v)−u). For generic fixed q and p the first argument on the left can now be any vector x. Thus I(x,q)=I(q,p) as a rational identity in three independent vectors. The left side is independent of p and the right side is independent of x. This forces I to be independent of both its arguments, proving the claim.

## Extension to observations every m ticks

**Proposition 2.** For the stated floor, h=.2 and the periodic graph with the specified finite decimal weights interpreted as exact rationals, every rational function conserved universally by Tᵐ is constant for every fixed positive integer m. This includes observations taken once per eight-tick checkerboard period.

This additional argument uses the tiny-amplitude region introduced by the floor. It applies to the mathematical map with the stated cutoff. It supplies no claim about observations restricted to amplitudes encountered in the simulation, and does not extend Proposition 2 to the unregularized map.

Let ε=10⁻⁵⁰. When every |qᵢ|<ε the step is linear,

    S(q,p)=(Bq−p,q),   B=(1.96−.4 log 10)Id + .04L.

The eigenvalues of L are algebraic because the finite matrix has rational entries. The number log 10 is transcendental by [Lindemann's theorem in the Encyclopedia of Mathematics](https://encyclopediaofmath.org/wiki/Lindemann_theorem). Thus each eigenvalue of B is transcendental. In particular, no eigenvalue is a root of any nonzero polynomial with integer coefficients.

First construct an open set of states for which Tᵐ=Sᵐ⁻¹T. The uniform vector is a zero mode of L. Let 2 cos θ = 1.96−.4 log 10, which lies strictly between −2 and 2. The ratio θ/π is irrational, since otherwise 2 cos θ would be the sum of a root of unity and its inverse. For any fixed finite m>1 all |cos(jθ)| are strictly below 1 for 1≤j≤m−1. Choose a constant a>ε close enough to ε that a|cos(jθ)|<ε at these finitely many j. Set q₀=a at every scalar entry, and choose p so that q₁=a cos θ at every entry. Then qⱼ=a cos(jθ) for 1≤j≤m: all the steps after the first use the linear map until time m. Strict inequalities and continuity ensure the same branch pattern on a nonempty open neighborhood. This construction uses exact reals and the initial p can be chosen freely.

Now cross multiply the conservation identity on this open set. Applying the logarithm-independence argument to its first step gives

    I(Sᵐ⁻¹(x,q)) = I(q,p)

for arbitrary independent x,q,p. Thus I is independent of its second argument and can be written J(q). The first block of Sᵐ⁻¹(x,q) is Pₘ₋₁(B)x−Pₘ₋₂(B)q, where P₋₁=0, P₀=1 and Pₖ(t)=tPₖ₋₁(t)−Pₖ₋₂(t). The matrix Pₘ₋₁(B) is invertible because its defining polynomial is nonzero with integer coefficients and B has no algebraic eigenvalue. Varying x now makes the first block arbitrary. Hence J is constant.

## Independent finite-dimensional checks

The [numerical check](polynomial.md) uses two invariant subspaces, an all-uniform field and a field with one real value per checkerboard parity. The latter is invariant because every edge changes parity. It samples all nonconstant monomials of the current and previous slices through degree four and computes the rank of their one-step changes at 70-digit precision. In the nonlinear rule the ranks are 14 of 14 and 69 of 69. With the logarithmic term removed the ranks fall to 12 and 64, and the ordinary linear invariant

    I(q,p) = ‖q‖²+‖p‖²−qᵀAp

is recovered exactly at the recorded precision for the corresponding symmetric update matrix A. Both rank tolerances give the same results. These low-degree samples check the implementation. The universal statements above follow from identities.

For symmetric L the Jacobian wherever differentiable has block form [[Dg,−Id],[Id,0]] with Dg symmetric. Direct multiplication shows it preserves the canonical symplectic form. Symplecticity constrains the evolution even when no rational scalar first integral exists.

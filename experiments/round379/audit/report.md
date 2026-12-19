# Independent audit of the exchange restriction

**The conditional result holds even without assuming spatial isotropy.** It requires the same constant numerator for static exchange, moving binding and radiation. This is an effective consistency test. It does not derive a mediator from the canonical lattice.

## Proof without rotational symmetry

Use a Minkowski inner product of signature (+,−,−,−) to express the assumed clock law and wave cone. Write xx for the rank-one stress x⊗x, and x² for x·x. Suppose K is a real symmetric bilinear form on symmetric stresses. Normalize K(ee,ee)=1 for the rest time axis e. Assume the [moving binding calculation](../../round371/inertia/derivation.md) generalizes with a common wave denominator and attractive exchange. Impose the resulting exact ideal clock requirement K(xx,xx)=(x²)² for x=(1,v) in an open set of velocities. By homogeneity and polynomial continuation this holds for every x. It is a hypothesis about a continuum reduction.

For every null k assume K is positive semidefinite on stresses satisfying kμ T^μν=0. Define

    F(x,y) = K(xx,yy) − x² y².

Then F(x,x)=0. The linear coefficient in F(x+t y,x+t y) vanishes. By symmetry this makes F(x,y+c x)=F(x,y). For k null, kk is a conserved source with zero quadratic form. Positivity of K on kk+t yy for every real t implies K(kk,yy)=0 whenever k·y=0. Thus F(k,y)=0 too.

Fix a spacelike unit y. Restricted to the orthogonal complement of y, F(x,y) is a quadratic form in three variables vanishing everywhere on the null cone. Substitution of (1,cos θ,sin θ) in an orthonormal frame eliminates all cross terms and makes each spatial coefficient the negative of the time coefficient. Hence F(x,y)=d(y)x² there. Symmetry gives d(y)=d(z) for orthogonal unit spacelike y,z. Any two such unit vectors, orthogonal or otherwise, have a common unit spacelike perpendicular since the simultaneous orthogonal complement intersects a fixed spatial three-plane in at least one dimension. Thus d is constant.

By shift invariance, project x perpendicular to y. By homogeneity in y and polynomial continuation from spacelike y,

    F(x,y) = d [(x·y)² − x² y²].
    K(T,S) = d Tμν S^μν + (1−d) tr₄(T) tr₄(S).

The second line follows because rank-one stresses span the symmetric stresses. For null k along z, the conserved source has T⁰ν=Tᶻν. Decompose its transverse two-by-two block into trace τ and traceless part H. Direct substitution gives

    K(T,T) = d ||H||² + (1−d/2) τ².

Both parts vary independently, proving 0 ≤ d ≤ 2. A further demand that transverse isotropic radiation vanish selects d=2. That demand would require separate physical evidence. No common boost symmetry of K was postulated, although the wave cone and diagonal time law already encode relativistic structure.

## What weaker clock measurements imply

For the isotropic parametrization write d=1+A, t=2A+B+2, R=1+2A+B+C+D, L=A+C. At x=|v|²,

    K(v,v) − (1−x)² = t x(1−x) + R x².

Write r=T⁰⁰, j=(T⁰ˣ,T⁰ʸ). The null quadratic form is

    R r² + 2L rτ + (C+D/2) τ² + (B+2D)|j|² + D||H||².

If R=0, positivity gives L=0 and B+2D=D−d≥0. Setting ε=D−d, one obtains K(v,v)=(1−x)[1−(1+ε)x]. Attraction arbitrarily near x=1 forces ε=0. One exact interior diagonal equality also suffices with R=0. This version uses collinear luminal cancellation as extra input.

Low-speed agreement through order v² alone fails. The choice (A,B,C,D)=(2,−6,−2,4) gives d=3 and K(v,v)=(1−x)²+x². Its null form r²+2|j|²+4||H||² is positive semidefinite.

With inexact tests, positivity gives L² ≤ R(C+D/2), D≥0 and R≥0. Substituting D=d+R−t−L gives

    t−R−√[R(1+R−t)] ≤ d ≤ 2+9R/8−t.

For the upper bound maximize L−2L²/R over L when R>0. The lower bound uses C+D/2 ≤ C+D=1+R−t. Inverting the two diagonal residuals at speeds .22 and .31 amplifies a common absolute error bound by up to 52.19 for t and 599.12 for R. These are errors in the normalized exchange numerator. Translating packet phase errors into such bounds additionally requires a known binding fraction, a stationary family and controlled lattice corrections.

## Scope and sign

The sign convention takes a positive scalar numerator to give attractive static potential −K/|q|² and positive radiative weight on the common pole. The residue of the literal function 1/(|q|²−ω²) at positive ω carries an extra minus sign. Mixing those conventions would reverse the positivity test. If the common numerator had the opposite radiative sign, the two transverse inequalities would require d≤0 and d≥2 simultaneously. If the static force includes independent instantaneous terms, or if the numerator depends on transfer direction or frequency, the pole test alone does not restrict the full static force this way. The condition also requires positivity on coherent superpositions of conserved stresses. Nonnegativity on isolated source examples need not suffice.

This result constrains a candidate exchange law. It establishes neither a microscopic realization nor exact stress conservation, universal timing, nonlinear self-coupling or matter stability in the simulated world.

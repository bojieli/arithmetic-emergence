# Uniform isolation and spatial decay of magnetic band projectors

For five counter states the complete short transverse spectrum has five simple, uniformly separated bands within each primitive harmonic. For harmonic classes 1 and 2 the minimum gaps exceed **0.52014702 and 0.15717856** respectively. A rigorous bound on every matrix Fourier coefficient of an individual projector is

    ‖Π̂ⱼ(m,n)‖₂ ≤ 250 exp[−α(|m|+|n|)],    α = .135 or .070.

Here m,n count microscopic translations. The proof includes complex momenta and uses no grid interpolation. The bound survives adding the actual fifth steps at any positive short weight. With 25 counter states a primitive harmonic has a different behavior. Its mixed operator cannot have a refinement-independent exponential decay rate for the extremal band.

## Operator and real gap certificate

In the primitive q-dimensional sector let X be a cyclic shift and Y diagonal with entries exp(2πirj/q), with r coprime to q. Choose the shift orientation consistently with the counter. Write

    A(x,y) = exp(ix)X + exp(−ix)X* + exp(iy)Y + exp(−iy)Y*.

The arguments x,y are angles per unit step. Hermitian conjugation applies only to the constant matrices. For odd q=5 or 25,

    det(tI−A) = P(t) − f(x,y),     f = 2cos(qx)+2cos(qy).

Indeed conjugation by the generators shifts the angles independently by 2π/q up to a unit modulo q. The determinant has total Laurent degree ≤q. Its only nonconstant Fourier modes are therefore ±q along one axis, each with coefficient −1 from the determinant of a full cycle or of the diagonal phase. In particular P=det(tI−A(0,0))+4. Expanding that cycle gives the open-chain determinant minus its interior determinant minus two. For q=5 the recurrence yields

    P(t) = t⁵ − 10t³ + [15−10cos(2πr/5)]t.

To see the linear coefficient directly, tr A²=20, tr A⁴=5[28+8cos(2πr/5)] from four-step closed walks, and Newton's identities give the expression above. The odd traces below order five vanish.

For each r the program brackets all q roots of P=4 and all q roots of P=−4 using disjoint sign changes. It verifies that the intervals between corresponding roots are mutually disjoint. Each interval contains a root of P=f for every real −4≤f≤4 by continuity. Degree q leaves precisely one in each, including multiplicity. Consecutive intervals attain their minimum separation simultaneously at one endpoint f=±4 because the roots of P=0 are simple and their slopes alternate. The real five-band minima are approximately .520147021340 and .157178562672. Uniform lower bounds on |P′| are 7.63932 and 6.89153.

For the actual q=5 spatial operator, the fifth steps contribute the scalar f times identity to the transverse adjacency. Axial steps contribute a scalar in transverse coordinates as well. At fixed momentum the Laplacian gaps therefore equal the listed gaps multiplied by the short weight K. Projectors are unchanged for K>0. There is no positive uniform physical gap in microscopic units as K tends to zero. Energies at different momenta can overlap. The claims concern each primitive irrep separately. Copies in a larger magnetic cell and coincidences between harmonics are allowed. The projector on a full copy space is a band projector tensored with identity. No globally smooth eigenvector gauge is needed.

## Analyticity, optimal common strip and explicit constants

Let c range over roots of P′. They are all real by interlacing. Set F=min |P(c)|. On a strip with |Im x|,|Im y|≤α we have |f|≤4cosh(qα). For any R with 4cosh(qα)≤R<F the inverse branches of P are simple over the complex disk |f|≤R. Continuing from zero gives a single-valued labeling because there are no critical values inside that simply connected disk.

This criterion is sharp for a common polystrip of all bands. At α*=acosh(F/4)/q one can attain f=P(c) with x=y=iα* or x=y=π/q+iα*. The simple critical point gives a square-root splitting under a diagonal variation, since the derivative of f does not vanish there. The two approaching rank-one projectors cannot both stay analytic, as the eigenvalues would then be traces of analytic products. In fact an analytic continuation of either one through the branch point is impossible. For q=5 the outward brackets on α* are

* r=1 or 4 lies between .145838653 and .145838654.
* r=2 or 3 lies between .075772522 and .075772523.

These thresholds apply to all bands together. A particular band away from the first collision can extend farther.

For explicit estimates choose R=5 and 4.25 respectively at α=.135 and .070. The q real intervals |P(u)|≤R stay disjoint. Since P has only real roots, |P(u+iv)|≥|P(u)|. Hence each complex root's real part stays in its corresponding enlarged interval. Their smallest interval gaps exceed .16295958 and .05859348. The same real-root inequality applies to P′. On every enlarged interval log |P′| is concave as a sum of logarithms of absolute linear factors. Evaluation at outward endpoints, with the intervening critical points checked separately, gives |P′|>2.65457 and >2.69633.

For t=tⱼ the projector is adj(tI−A)/P′(t). The traceless shift matrices are pairwise orthogonal in the Frobenius inner product. Since |t|≤‖A‖≤4cosh α,

    ‖tI−A‖_F² ≤ 5[4cosh(2α) + 16cosh² α] < 103.

The norm of the adjugate is the product of the four largest singular values, at most (103/4)². Dividing by |P′| gives a common norm bound 250. Shifting each contour of the 2π-periodic Fourier integral gives the stated coefficient estimate. Cruder product bounds in certificates.txt are cross-checks. The corresponding guaranteed decay lengths are at most 7.41 and 14.29 unit steps, with a conservative prefactor. For truncation outside Manhattan radius L the absolute tail is at most

    1000 z^(L+1) [(L+1)−Lz]/(1−z)²,     z=exp(−α).

This uses 4s sites at radius s≥1. In a cell convention with five microscopic sites along X, a coefficient connecting residues i and j at separation a cells carries displacement 5a+i−j up to orientation. The exponential rate in that cell coordinate is 5α with a bounded residue correction. The same conversion applies along any folded coordinate. The finite strip precludes exact finite range for the colliding individual projectors. A sum of projectors can cancel singularities.

## What carries over to 25 states?

A harmonic divisible by five but nonzero modulo 25 reduces to the five-dimensional case after resolving central phases. For a primitive harmonic, the **short-only** 25-band adjacency still satisfies the determinant formula with q=25. All ten primitive classes up to sign pass the real interval check. The smallest certified gap exceeds 2.40×10⁻¹¹, in class 2. Evaluating |P| at one midpoint in each real gap bounds the intervening critical height from below. All classes satisfy F>4cosh(25·3.5×10⁻⁷). This certifies a very narrow common complex strip for the short-only operator. It is a sufficient rate.

For the actual **mixed** adjacency write

    A_mix = K A(x,y) + H[exp(5ix)X⁵ + exp(−5ix)X*⁵
                       + exp(5iy)Y⁵ + exp(−5iy)Y*⁵],
    K=.20890894205034952 ε²,      H=1+.20890894205034952−K.

The fifth powers commute with one another, yet fail to commute with both unit generators. Their common eigenvectors are independent of x,y. The joint characters are the 25 pairs of fifth roots, once each, by diagonalizing X⁵ on each five-site residue orbit where Y⁵ is constant. At y=0 the unperturbed eigenvalues are

    d_ab(x) = 2H[cos(5x+2πa/5)+cos(2πb/5)].

The two top levels exchange order at x₀=π/25, corresponding to (a,b)=(0,0),(−1,0). This yields a quantitative obstruction. Put δ=K/H≤.01. On the complex circle x=x₀+z, |z|=δ, the two levels have separation

    4H sin(π/5)|sin(5z)| > 11K.

Indeed |sin w|≥|w|−(sinh |w|−|w|) for |w|≤.05. At the center all other levels are at least 1.38H below those two. Each level changes by at most 10Hδ cosh(.05) along the circle. Meanwhile the perturbation has norm ≤K(2+2cosh δ)<4.01K. The unperturbed matrix is normal even at complex x, so its spectral disks of radius 4.01K contain the perturbed eigenvalues by the resolvent inequality. Each of the two distinguished disks remains separated from every other disk and contains one eigenvalue by turning on K continuously.

If the top projector were analytic on a strip wider than δ, the trace of its product with A_mix would be analytic there. Along the upper semicircle it must stay in the same labeled disk by continuity. On the opposite real endpoint the highest eigenvalue belongs to the other disk, a contradiction. Thus the top projector's exponential rate along X cannot exceed K/H. This result allows an arbitrarily large prefactor. It implies a required range scale of at least H/K in unit steps, about 369 at ε=1/8 and 94,809 at ε=1/128. No claim of a real-axis degeneracy at fixed positive K is needed. The result applies to an individual top adjacency band, equivalently the bottom Laplacian band. Clusters or alternative observables may have different locality.

## Finite checks and replay

Run `sh replay.sh` with Python 3 and system LAPACK providing zheev_. It limits BLAS threads to one. check.py supplies candidate roots. certify.py uses integer intervals in units of 10⁻⁹⁶ and verifies signs independently. Machin's identity for π uses 110 arctangent terms with alternating remainders. Cosine and hyperbolic cosine use degree 180 with remainder bounded by exp(4)·4¹⁸²/182! < 10⁻⁹⁶. Candidate root brackets have radius 10⁻¹³, and the derivative brackets use 10⁻¹⁴. The tiny real gap at q=25 is larger than the enclosure widths. Floating-point presentation rounds some columns. The strict bounds quoted here are weakened from the integer comparisons.

At 81 real momentum pairs per five-state class the largest determinant residual was below 2.66×10⁻¹³. Direct polynomial projectors agreed with normalized eigenspace projectors within 5.78×10⁻¹⁵ componentwise. Fourier cuts x=y at 1024 and 2048 samples agreed within 10⁻¹³ on the tested modes. The two-point logarithmic decay slopes were .1528 and .0793 on finite cuts, consistent with approach toward the strip thresholds. These are diagonal-cut coefficients, not individual two-dimensional kernel entries.

For primitive 25-state harmonics at ε=1/8 through 1/512, the operator norm of the difference of the two real top projectors at x₀±δ was at least .9858. mixed.txt separates direct same-momentum gaps from global window overlap. Values near machine precision are unresolved. Neither finite sampling nor the analytic obstruction settles simplicity of every mixed band at a given fixed ε. Floating output hashes can vary by LAPACK build.

# Geometry, projection and numerical checks

## Positive spatial operator

Consider unitary moves U and V acting on complex functions of the visible position and of a counter z modulo m. Evaluate U at the neighbor x+1 and V at (y+1,z+qx). In harmonic r the commutator takes the form

    UV = exp(2πir q/m) VU.

Changing the sign convention conjugates the phases. Put n=m/gcd(m,rq), the order of the commutator phase. Define the positive transverse Laplacian of stride j by

    Dⱼ = 4I − Uʲ − U⁻ʲ − Vʲ − V⁻ʲ.

The third, commuting direction contributes another nonnegative difference term. Its zero momentum gives zero energy, so it can be omitted in the existence test. The operator at issue is

    L = K D₁ + W Dₛ,    K = κ₀ε²,    W = 1+κ₀−K,    κ₀ ≈ .20890894205.

For the alternating checker, all strides must be odd and periodic lengths even. Each axis then contributes the same checker eigenvalue, giving C = 12(1+κ₀) in three dimensions. At the exact marginal threshold the unscaled angular frequency satisfies ω² = A λ + O(λ²) near spatial eigenvalue λ=0, A≈1.00000927. The sampled frequency in macroscopic time is H=ω/ε. As [derived for R117](../../round117/species/methods.md), the upper checker endpoint has a strictly positive detuning from temporal aliasing. Thus bounded low-branch frequencies are equivalent to λ=O(ε²). For even strides our checks concern the spatial operator alone. No continuation of the checker through an even stride is assumed.

## Necessary and sufficient condition

For a unit vector f define a=‖(Uˢ−I)f‖ and b=‖(Vˢ−I)f‖. Then ⟨f,Dₛ f⟩=a²+b². The two paths UˢVˢf and VˢUˢf differ by a phase exp(2πirqs²/m). By comparing each path with f,

    2|sin(πrqs²/m)| ≤ 2(a+b),
    ⟨f,Dₛ f⟩ ≥ ½ sin²(πrqs²/m).

If n does not divide s² there is a positive gap independent of ε and of Bloch momentum. This estimate is for fixed integer parameters. It does not give a uniform separation as m or the twist varies.

If n divides s², let b₀ be y modulo s, using representatives from 0 to s−1. The wave

    exp[2πir(z−qx(y−b₀))/m]

is unchanged by every positive and negative stride. It is periodic on a cell whose periods are multiples of ms. Multiplication by any function of x,y modulo s and the corresponding commuting spatial residue preserves this property. The short Laplacian has bounded norm. The variational principle therefore gives an O(ε²) eigenvalue at zero cell momentum. On the infinite lattice this means a periodic Bloch wave or the spectral infimum, without a square-integrable uniform wave. Multiplying by a plane wave with phase increment O(ε) still gives a stride Rayleigh quotient O(ε²). The positive-gap obstruction and this construction prove the first test.

For a second nonnegative stride t with coefficient c ε^a, c>0, a≥0, replace W by W−c ε^a and assume the remaining stride-s coefficient has a positive limit. If a≥2, bounded-frequency existence is unchanged. If 0≤a<2 a bounded-frequency sequence must approach invariance under both strides. Bézout's identity writes moves of length g=gcd(s,t) as fixed products of these moves and their inverses. Their deviations from identity on such a sequence tend to zero by the triangle inequality. The same commutator bound now forces n to divide g². Conversely the g-stride invariant wave is invariant under both s and t. This condition includes the mixed rectangles of area st. It also shows that at exactly a=2 the additional stride may change the leading mass matrix while preserving existence.

## Coherent short transport

Let Π project onto the simultaneous fixed space of Uˢ and Vˢ on a compatible periodic cell. If n divides s, both unit moves preserve this space. Otherwise VˢUf differs from Uf by a fixed nontrivial phase for each f in the space. Unitarity gives orthogonality to every vector fixed by Vˢ. The same holds for each direction and sign. Therefore, when n divides s² but does not divide s,

    Π U Π = Π V Π = 0,      Π D₁ Π = 4 Π.

At zero Bloch phase and for a fixed cell the leading matrix of λ/ε² on the stride kernel is κ₀ΠD₁Π, by splitting off the finite orthogonal block with strictly positive stride spectrum. Equivalently, off-diagonal short couplings enter the Schur complement in second order in K. For the noncoherent sector this gives the transverse value 4κ₀ ≈ .83563577. The short commuting direction is additional. If its residual momentum vanishes the limiting rest frequency is √(4Aκ₀). A slowly varying spatial envelope also has a kinetic term from the stride motion. The projected short-step statement concerns internal transport and does not prohibit motion in physical space.

## Finite-period qualifications

Take canonical representatives x=0,…,X−1 and y=0,…,Y−1 with the specified direct wrap, no additional counter offset at a boundary, and the same qx shift on every positive Y step. Write

    a = gcd(X,s),       b = gcd(Y,s),       t = Y/b,
    D = n/gcd(n,st).

An X stride orbit consists of all x≡i mod a. A stride-constant wave is constant on that X orbit at fixed y in its harmonic coordinates. A Y stride adds a phase depending on x. If a<X, the phase is independent of the representative precisely when n divides sa. Otherwise the entire harmonic kernel vanishes. If a=X the X stride is the identity and imposes no such test. On a surviving orbit the Y stride cycle has t steps and requires n to divide sti, or equivalently D to divide i. Each allowed X orbit supports one phase solution per Y orbit. Thus the complex rank in harmonic r is

    0                              if a<X and n does not divide sa,
    b [1+floor((a−1)/D)]           otherwise.

A commuting W period multiplies the rank by gcd(W,s). For real fields the conjugate labels combine into pairs. If m divides qX, the unit twist is homogeneous across the X seam. In a single harmonic it suffices that n divide X. Then the test reduces to n dividing s² for existence because n divides sa exactly when n divides s², and i=0 is allowed. Even with existence the rank can fall because a nonzero i fails its Y cycle. A rank of s² per transverse cell is guaranteed when both periods are multiples of ms. Nontrivial seam gauge transitions or open edges require their own cycle conditions.

[finite.py](finite.py) independently assigns a phase in integers modulo m to every point reached by X and Y stride hops. A conflicting assignment eliminates that orbit. The check used 164 anchor cases, 44,226 seeded random period assignments and 14,742 tests with X=m. Across 59,132 cases there were 16,227 full kernels, 3,579 partial kernels and 39,326 empty kernels. Here “full” means one mode per transverse orbit, which can differ from s² if the lengths are incommensurate. All 3,500 exceptions to the simple existence rule involved a seam. A collapsed X stride can even permit modes despite an incompatible infinite-lattice square.

## The reduced nonlinear operator

For a common periodic cell with periods multiples of ms write

    m₂ = gcd(m,qs²),       m₁ = gcd(m,qs).
    a = x mod s,   b = y mod s,   c = z−qx(y−b) mod m₂.

The permitted harmonics of a stride-constant wave are the multiples of m/m₂. The three displayed coordinates (and W modulo s if present) are unchanged along all stride edges. Every such wave is a function of these coordinates. One way to see completeness is to sum the rank s² over the m₂ allowed characters on the compatible plane. Equivalently these are exactly the connected components of the stride graph. Π is the conditional average over positions with the same coordinates.

Let E average over c values with the same residue modulo m₁. The projected short X step reads the average E at (a+1,b,c), and the projected short Y step reads E at (a,b+1,c+qa). A reverse step uses the inverse shift. To derive these formulas write x=a+si, y=b+sj. An X step changes c by −qsj, averaging uniformly over the subgroup generated by qs. A Y step adds qa+qsi plus a multiple of qs on a wrap of b. This produces the same counter average. The W short step needs no average. Thus the projected stencil in the labeled coordinates depends on the twist only through m₂, m₁ and q modulo m₁.

The full stride kernel is a pointwise algebra. For kernel elements f and an arbitrary h, Π(fh)=fΠh. P, the counter mean, commutes with Π. The neutral spatial Laplacian commutes with the ordinary stride average on the neutral sector, so TP with T=I−L/C also commutes with Π. For a kernel field u, S=TPu and v=(I−P)u+S are in the kernel. The [R119 interaction](../../round119/affine/report.md) uses B=bε(S) pointwise and

    M = v Lv − ½ L(v²),      J = B Lv + L(Bv) − v LB,
    acceleration = γ [TP(bε′(S)M + J) + (I−P)J].

Projecting its output therefore replaces L by ΠLΠ in these formulas. No unverified averaging rule for a product of two unrestricted fields is needed. This is an exact projected vector field for inputs inside the kernel. Freely evolved fields can leave the kernel. Only the coherent subalgebra of functions of c modulo m₁ is guaranteed closed under all short operations, pointwise operations and affine updates of the deviations. The claim assumes the affine carrier range when applied to the R119 law.

[quotient.py](quotient.py) checked two independent pseudorandom preparations and one coherent counter control at ε=1 and 1/4 for q=1,6,11,16,21. The full cell has 25×25×5 visible values and 25 counters. It represents deviations repeated on a 50×50×10 torus with a checker, whose known contribution is annihilated by the filters. The code evaluates full edge squares and the endpoint variation, then averages by the coordinate map. The reduced side instead uses the three displayed algebraic identities. All projected short Laplacians agreed to 1.12 × 10⁻¹⁶ absolute, all densities to 8.68 × 10⁻¹⁸, and all added accelerations to 5.09 × 10⁻²¹. The coherent preparation had no detectable leakage above 2.78 × 10⁻¹⁷. The unprojected control at generic input differed by up to .07893 in the Laplacian and 2.97 × 10⁻⁶ in the added force.

## Which product phases and which twists are observable?

All coherent counter labels are r=(m/m₁)k. Even with perfect phase extraction the family exp(2πikqab/m₁) for all k identifies ab only modulo

    m₁/gcd(m₁,q) = gcd(s,m/gcd(m,q)).

This bounds the information from these commutator phases alone. It does not limit unrelated encoding of operands into amplitudes or spatial labels. Formally allowing every slow label would replace s by s² in the bound. Those extra labels lose their coherent short transport and cannot automatically implement this larger readout.

[info.py](info.py) tests labeled projected rows for m=2,…,40 and s=3,…,9. At a=1, b=0 and c=0 the positive Y projected row has support q modulo m₁ within the m₂ counter classes. The number of available labels and this row recover m₂, m₁ and q modulo m₁ if the coordinates are known, the positive direction can be resolved and all rows can be probed. At m=25 and s=5 the four classes of unit twists each have size five. The other five twists are singletons. For a uniform prior over q, the conditional entropy left by this ideal observation is (20/25)log₂5 ≈ 1.85754 bits. The information in the observation is about 2.78631 bits. These are properties of the specified readout and prior.

Unknown counter labels introduce an additional ambiguity. For any unit u modulo m, the change z→uz carries the labeled q graph to the uq graph and permutes harmonic labels. No unlabeled spectrum can distinguish these two rules. Even with a fixed real harmonic pair the sign of q cannot be recovered from its zero-momentum eigenvalues. An oriented complex phase measurement would provide different information.

## Where the hidden twist returns

For m=25, s=5, r=1 and q≡1 mod 5 choose kₓ=kᵧ=0 in a magnetic cell with 25 X positions and a single Y Fourier momentum. Divide L by W, and put t=K/W. The transverse block is D+t(4I−B) with D=D₅ and B=U+U⁻¹+V+V⁻¹. D has a simple zero eigenvector χ supported uniformly on x divisible by five. The orbit Uⁱ Vʲχ for i,j=0,…,4 is an orthonormal basis. In that basis D has diagonal entries

    4−2 cos(2πi/5)−2 cos(2πj/5).

Each application of B shifts one of these indices by ±1 and carries its magnetic phase. Subtract 4tI and let δ be the eigenvalue approaching zero. If Q₀ projects off χ, a=Q₀Bχ, D₊ the positive restriction and B₊=Q₀BQ₀ on this complement, the Schur equation reads

    δ = −t² ⟨a,(D₊−tB₊−δI)⁻¹ a⟩.

For d=2−2 cos(2π/5), d₂=2−2 cos(4π/5) the four immediate intermediate states each have energy d. The quadratic shift is −4t²/d. There is no three-step return on a five-cycle. At fourth order, substituting the quadratic shift into the denominator gives +16/d³. Four collinear walks through twice-displaced states give −4/(d²d₂). In the sixteen mixed-axis returns that avoid χ at the second step, eight retrace and eight encircle a unit plaquette. Their combined contribution is −[8+8 cos(2πq/25)]/(2d³). Thus

    λ/W = 4t − 4t²/d + [(12−4 cos(2πq/25))/d³ − 4/(d²d₂)] t⁴ + O(t⁵).

The expansion is local at zero momentum and a simple eigenvalue. It concerns the lowest branch in this labeled magnetic block. A difference of order t⁴ here means order ε⁶ in λ/ε². Since the limiting rescaled frequency is positive and its squared value has positive derivative with respect to λ/ε², the leading order in the rescaled frequency is also ε⁶. The numerical differences quoted in the [report](report.md) are specifically differences of λ/ε².

[fourth.py](fourth.py) builds the original 25×25 real-space matrix at 77 decimal digits. It eliminates all coordinates except x=0, with positive pivots in the remaining block, and solves the scalar complement by Newton iteration. At the reported root the maximum absolute residual was below 10⁻⁶⁷. The scalar complement changed sign across a 2 × 10⁻⁶⁵ interval. This is a precision check, without interval certification of rounding. At ε=1 the fourth-order prediction of the difference between q=1 and q=6 missed by 17.4%. At 1/8 the relative error was 3.57 × 10⁻⁵ or less. At 1/1024 it was below 1.33 × 10⁻¹³. All five projected-equivalent unit twists gave distinct eigenvalues at each finite scale. The sign reversal control agreed to 10⁻⁶⁶.

## Independent spectra and replay

[modes.py](modes.py) reduces rq/m modulo one to a rational p/n and builds the n×n Hermitian magnetic matrix with a shift by j in X and diagonal 4−2 cos(2πpjx/n+jkᵧ) for each stride j. It measures nullity at zero Bloch phase and checks the spectral lower bound there and at kₓ=.117, kᵧ=−.203. The zero-Y Fourier slice has expected nullity gcd(n,s)²/n under the divisibility condition and zero otherwise. This rank counts only that slice. The projected 4I test and short-link invariance test use the computed eigenvectors. The maximum residual was 1.78 × 10⁻¹⁵ or less. Of 44,226 assignments, 31,326 were gapped, 11,756 were coherent and 1,144 were slow without coherent short steps. Equivalent fractions shared 4,410 numerical solves at each momentum.

Seventeen anchor spectra and 24 extra-stride tests used ε=1 through 1/1024 in powers of two. For the extra stride the coefficient was .25 ε^a with a=0,1,2,4. Every final two-scale λ exponent exceeded 1.5 when predicted bounded and was below 1.5 otherwise. This is a numerical convergence check alongside the earlier exact criterion.

Run sh replay.sh with Python 3, shasum and an LP64 LAPACK library. Keep the [R117 eigensolver](../../round117/species/eig.py) in place. The replay checks both local plans, reconstructs all results, and verifies the five JSON files. Floating-point checksums can vary across platforms. Local hashes do not independently certify chronology.

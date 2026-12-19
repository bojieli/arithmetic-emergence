# A nonlinear echo distinguishes arithmetic hidden from every linear frequency

Within a particular extended five-counter family we can change whether rectangular loops multiply without changing any linear frequency. Even the entire linear return at the launch site agrees. The first difference in the quadratic response of that site is at order 24 in time. This is a model-specific observability theorem. It uses the canonical R372 nonlinearity, modified spatial links and the repeated transverse cell below. It neither establishes an intrinsic preference for multiplication nor identifies arbitrary hidden graphs.

## What propagation reveals

The R375 exception gives one- and two-column east steps equal strength. At zero coarse momentum every permutation of the five north increments f has the same spectrum for all transverse k. Of these 120 permutations, 20 give a product up to choice of unit. Test nonzero longitudinal wave number p per site. If U is the cyclic column shift, the east part of the primitive matrix before division by eight is

    2I − [B(p)U + B(2p)U² + adjoint]/2.

Ordinary hops give B(p)=exp(ip). The R372 variant uses the signed weighted sum of exp(ijp) given by scan.py and averages the original east operator with its double-hop version. All remaining fifth-step spatial terms are scalar in the cell and cannot cause splitting.

At p=π/5 neither extension admits any common frequency across the five transverse patterns except for the 20 affine rules. This holds over all 3125 functions. Subtracting f(0) just permutes the patterns. cert.py evaluates the monic characteristic polynomials after dropping a common constant and scale. The polynomial traces obey the Newton recursion through order five. We reduce the primitive tenth root to order-ten elements in finite fields, with all denominators invertible. A common algebraic root must survive reduction by integrality as in R375. For ordinary links the primes 31 and 41 exclude every nonaffine candidate jointly. For signed links 31 alone suffices. Affine spectra agree by cyclic conjugation.

At small p the effect can be nearly invisible. For f=(0,1,3,2,4) the largest difference of lowest squared frequencies approaches .03101948 p² with ordinary hops and about 304.467 p⁸ with signed hops. These are high-precision numerical estimates, not error bounds. Terms of orders one to six vanish in the signed symbol. The order-seven term is imaginary and antisymmetric and has zero first-order expectation in a simple real rest eigenstate. The observed splitting therefore does not imply different leading long-wave speeds. The scalar G term was omitted in high.py because it cancels in differences.

## An exact exception at all wavelengths

Use east steps of lengths one and three instead, equally weighted. At a fixed momentum let T=hU+gU²+adjoint be the zero-diagonal east part. Now h=−exp(ip)/2 and g=−exp(−3ip)/2 since the backward three-step hop advances the cell index by two. The north part D is diagonal, with entries permuted when f changes among permutations. Drop common scalar terms. Define

    A = |h|²−|g|²,      B = Re(h² conjugate(g)−h g²)
    C = Σᵢ Dᵢ Dᵢ₊₁,      E = Σᵢ Dᵢ²(Dᵢ₋₁+Dᵢ₊₁).

The first three traces of powers of T+D are symmetric functions of the diagonal entries. Up to such symmetric terms the fourth trace is 4AC and the fifth is 10BC+5AE. To see this, the only fourth-order cyclic word sensitive to ordering is 2 tr(DTDT). At order five they are 5 tr(DTDT²) and 5 tr(D²TDT). The sums over all unordered pairs are permutation invariant. Subtract the distance-two pair coefficient from the distance-one coefficient in each word to get the expressions above.

Both A and B vanish for the one- and three-step rule. The first five power sums determine the characteristic polynomial. This is true for arbitrary real D and every p. Differentiating the determinant with respect to any Dᵢ gives its diagonal cofactor up to sign. Thus the diagonal resolvents agree for columns matched by the same value of f. In particular all f with f(0)=0 have the same linear return at column zero for identical site launch. In the repeated transverse cell adding a constant c to f just relabels z by adding cy. These statements concern frequencies and matched on-site returns, not off-site transfer matrices or eigenvectors.

The signed alternative h=−|z|²z/2, g=−conjugate(z)³/2 with z the R372 signed symbol also makes A=B=0. It retains a positive semidefinite east energy since |z|≤1 from the R362 square identity. hidden.py checks both choices and negative controls. The two exact examples had maximum spectral differences below 8×10⁻¹⁵ across the tested permutations, patterns and momenta.

## How nonlinearity breaks the ambiguity

Use the ordinary one- and three-step east rule with N columns, five rows and five counter states, uniform on the third spatial axis. North increments are f(x mod 5). Each east hop ±1, ±3 has half the weight of a north hop. Divide the Laplacian by eight to form M. The fifth-step contribution G is T₅/25+T₅²/300 with T₅ the centered second difference with positive diagonal. The canonical equation is

    q″ = −(1+q) M(q+q²/2) − Gq.

Products here are sitewise. Give one site displacement a with zero velocities. Write q=a u+a²v+O(a³), L=M+G. Matching powers gives

    u″ = −Lu,       v″ = −Lv − u(Mu) − M(u²)/2.

A pulse and its sign reversal recover v through [q(a)+q(−a)]/(2a²) with error O(a²). The nonlinear term uses products across spatial modes. Linear frequency data alone do not fix those products.

On N=80 and 160 columns, at time steps .1 and .05 respectively, all 20 normalized nonaffine representatives separated from the affine reference in v. The maximum difference over 50 units ranged from .0000881 to .0001764. Corresponding linear differences stayed below 3×10⁻¹⁶. Reducing a from .02 to .01 reduced the maximum discrepancy from the variational prediction about fourfold in each case. These are small effects. At .01, a coefficient contrast of .000088 gives a raw even response contrast of only 8.8×10⁻⁹. This does not establish noise robustness.

## Exact check of the first difference

derivatives.py propagates integers U_j=1200ʲ u⁽²ʲ⁾(0) and V_j=2·1200ʲ v⁽²ʲ⁾(0) through j=12. All odd derivatives vanish by time reversal. Products use the binomial coefficients for the Leibniz rule. The matrices 1200M and 1200G are integral. For N=160 the on-site differences of V_j vanish up to j=11 inclusive. At j=12 all 20 nonaffine representatives give one of two integers

    −1810797304356079101562500000000
    −3621594608712158203125000000000.

Divide by 2·1200¹²·24! to obtain the coefficient of a² t²⁴ relative to the affine reference. independent.py computes ordinary Taylor coefficients using spatial rolls at N=260 modulo 1009 and 1013. Both checks matched every representative. At these orders no chain of twelve applications, each with maximum reach ten, can wind around either grid. This result is for the quadratic response. Other powers of amplitude have not been classified by onset time.

N=10 is a genuine exception. Each column connects to every column of opposite parity except its antipode. Each residue has one even and one odd representative and the fifth step pairs them. Applying any permutation to the five residue pairs while preserving parity leaves these connections unchanged. The graph relabeling also preserves the sitewise nonlinear law. Both the observed equality on this grid and its loss on larger grids have a structural explanation.

## Reproduction

From this folder run bash check.sh for the momentum scans, finite-field exclusion and 65-digit check. It installs mpmath 1.3.0 in a fresh temporary folder on cloudml. Run bash verify.sh for the trace identities, nonlinear pilot, variational dynamics and both integer checks. Output columns in quadratic.txt give N, time step, normalized f, affine flag, peak linear and quadratic differences, then peak extraction errors for amplitudes .02 and .01. The exact files give N, f, affine flag, first differing index and scaled coefficient, followed by separate verification counts in independent.txt.

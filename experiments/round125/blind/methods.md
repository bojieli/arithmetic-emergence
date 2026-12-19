# Blind inference from wave connections and return data

The [summary](report.md) distinguishes one-step graph tomography, a single-site return experiment, and a controlled check of the transformation algebra. None of the inference functions receives m, s or q. These are tests of an inverse problem with a known family of equations. They do not show that a physically embedded observer can prepare every required state.

## The projected graph

Take the [R123 model](../../round123/selection/methods.md) with visible axes X,Y,W, an odd stride s≥3 and counter z modulo m. A unit step along Y adds qx to z. Long moves are the corresponding sth powers. Use even periods with both transverse strides and all phases closing. Multiples of lcm(2,s,m/gcd(m,q)) transversely and 2s axially suffice. The long-link components are indexed by X,Y,W residues modulo s and the counter coordinate c=z−qx(y−(y mod s)) modulo m₂. Put

    g = gcd(m,q),    m₁ = gcd(m,qs),    m₂ = gcd(m,qs²),
    d = m₁/g,    b = m₂/m₁.

A transverse short step from a uniform distribution on a long component averages b counter copies in the neighboring residue. Each copy receives weight 1/b. An axial W short step moves deterministically and preserves the copy index. The projected adjacency B thus has row sum six. A complete component reachable by short and long moves has fixed z modulo g. It contains N=s³bd projected vertices. The whole projected graph has g isomorphic components.

The integer d is the order of q in the additive group modulo m₁. In one component we can relabel the coherent counter by multiplying by the inverse of q/g modulo d after subtracting the fixed coset and dividing by g. A positive Y step then advances the coherent counter by x modulo d. When d=1 this coordinate is trivial. Thus the connected projected graph can be constructed from an s×s transverse torus with a d-valued counter. Replace each transverse vertex by b independent copies, each transverse edge by all b² edges between the two sets of copies, and each edge weight by 1/b. Take the Cartesian product with an s-cycle along W. This graph is vertex-transitive. Translations of X are accompanied by counter shear, and translations of Y,W and counter shifts act transitively together with permutations of the b copies.

If n=m/g, then d=gcd(n,s) and b=gcd(n/d,s). In particular d divides s, b divides d and gcd(s,db)=d. Conversely these conditions suffice by taking m=db and q=1. This gives the complete list of possible types for each measured s. It is a list of projected graphs and does not fix the number of microscopic sites.

## Decoding the unweighted graph

The [decoder](observer.py) receives a neighbor query on randomly relabeled vertices. The degree is 4b+2. Every axial edge lies on 4b distinct simple four-cycles, all from one axial and one transverse step and their reverses. For s odd and at least three, a closed four-step walk cannot wind round a visible cycle. A net displacement of three would leave at most one other step, which cannot close. At s≥5 a winding already needs more steps.

In the underlying transverse graph before replacing vertices by copies a unit square closes precisely when d=1. In that case b=1 and all edges lie on four simple squares. When d>1, a given transverse edge has two mixed squares involving W. Every remaining transverse four-cycle must backtrack in the base graph. If the first endpoint is revisited using another copy there are (b−1)(4b−1) choices. The other endpoint gives the same number. Both endpoints are revisited in (b−1)² of those choices. The total number through the transverse edge is therefore

    2 + (b−1)(7b−1).

This is different from 4b for every integer b≥1. Count cycles by intersecting the neighbor sets of pairs of neighbors. The two marked axial edges at each vertex trace an s-cycle. A breadth-first search counts the connected vertices. Then d=N/(s³b). In the flat case d=b=1 and s is the cube root of N. The decoder checks the degree on the full visited component and the four-cycle pattern at the root and along the selected cycle. These checks do not certify membership in the model family.

[acquire.py](acquire.py) supplied 26 parameter triples in three random permutations each, plus two connected graphs with 531,441 vertices. The latter had (s,b,d)=(27,1,27) and (81,1,1). Their identical degree and connected size rule out identification from those statistics alone. The projected neighbor list was sorted by scrambled identifiers without direction labels. In a second acquisition, off-diagonal impulse coefficients in the microscopic tangent update take two magnitudes proportional to the short and long weights. We simulated this support directly from the exact edges. The decoder contracted the larger-magnitude connections by union-find before examining the short support. We assume both magnitudes are resolved, with no additive measurement noise in these tests. The largest raw case had 625,000 microscopic positions. A fresh impulse can be used for each column. No nonlinear evolution is inferred from this one-step measurement.

Four edge-deletion tests and four stretched projected axial cycles were rejected. In additional microscopic tests at m=25, q=1, s=5, the decoder rejected transverse periods 50×40 and 42×50. It accepted 40×50. In that last case the stride graph still has all the expected components, but short-edge weights need not be uniform after projection because of the X seam. Recognition of the support cannot establish the weights or the periodic boundary assumptions.

## Controlled multiplication and exact ambiguities

Once named positive and negative X,Y controls are added, a rectangle in the order +X,+Y,−X,−Y with side lengths i,j translates the coherent counter by qij. Within a component this operation has the same result as ij unit commutators. The first step averages the b copies. Start with a forward and reverse step to make that distribution uniform. The first positive return under repeated unit commutators occurs after exactly d repetitions. [commutator.py](commutator.py) checked all pairs with 0≤i,j<d in a newly scrambled transverse layer for each of the 80 inferred types and permutations. Equality of distributions was tested as equality of their uniform supports. The resulting 3,088 products include repetitions and the trivial d=1 tests. These named controls constitute additional access, independent of the anonymous graph inference. They are algebraic transformations rather than a wave-packet multiplication detector.

Multiplying the counter coordinate by any unit u modulo m gives an isomorphism from q to uq, including the complete microscopic graph. An anonymous observer cannot reconstruct that twist label. Independent disconnected replicas are also invisible from one connected component. At m=s=5 the two twists q=0 and q=1 have d=1 and d=5. All fields initially constant across z on both time slices remain constant across z under either rule. Their visible evolution is identical because every counter shift acts trivially. This gives an all-time impossibility result under neutral-only preparation and observation. [controls.py](controls.py) verified the first 40 linear ticks on both 5,000-position microscopic worlds.

## One local record

The projected return moments are aₙ=(Bⁿ)ᵢᵢ from and to one vertex. By transitivity they equal tr(Bⁿ)/N within the component. Three facts give an exact reconstruction.

1. a₂=2+4/b, the sum of squared incident weights.
2. The first positive odd moment occurs at n=s. Before then there is no odd closed walk in the locally bipartite covering graph. The two axial windings alone contribute two at s. The four pure transverse windings add 4/b since d divides s, and there are no other length-s odd returns.
3. B/6 is a finite irreducible symmetric stochastic matrix with an odd cycle. The normalized return aₙ/6ⁿ tends to 1/N, by the spectral decomposition. Thus d is known as well.

There is also a finite exact bound. After determining s and b, remove the contribution from the copies. In the subspace constant across the b copies the adjacency is the coherent six-direction adjacency B₁. In its orthogonal complement only the W cycle acts. If wₙ is its local moment, then aₙ=wₙ+[(B₁ⁿ)ᵢᵢ−wₙ]/b. The axial and transverse operators commute, so the coherent returns are the binomial convolution of wₙ and the transverse moments. The coefficient of the highest transverse moment is one. Successive subtraction therefore gives the transverse return sequence.

The coherent transverse graph has s²d vertices. Form an auxiliary disjoint union of s/d copies, always with s³ vertices. Local transverse moments times s³ give the power traces of this union. The first s³ traces determine its characteristic polynomial by Newton identities. Each connected component contributes one simple top eigenvalue four, so its multiplicity is s/d. This bounds the required horizon by s³ without supplying a prior upper bound on s. The argument is exact and gives no numerical conditioning guarantee.

[returns.py](returns.py) generates integer closed-walk counts on the actual twisted transverse torus and forms the rational moments by the copy and axial formulas. [infer.py](infer.py) independently enumerates unrestricted planar paths, accumulating signed area by adding the current x on a positive Y step and subtracting it on reversal. A return requires both displacements divisible by s and area divisible by d. The decoder tests possible divisors d only after finding s and b. The nine additional checks in [run.py](run.py) compare against direct weighted adjacency powers of a scrambled projected graph. The sample uses all types at odd strides from 3 through 21, then 25, 27 and 35, plus nine additional combinations of signed twists, replicas and modulus. The 74 exact records contain 65 distinct connected types.

For s=35 the cases d=5 and d=7 both with b=1 agree through tick nine. A planar closed curve of length at most eight encloses at most four unit squares in absolute signed area. This follows by multiplying the counts of positive horizontal and positive vertical steps. An enclosing 2×3 rectangle with one corner removed has length ten and area five. At length ten the two adjacency moments are 638,916 and 638,756. This is an exact early-time ambiguity. It also illustrates why a single late return need not be interpreted as a measured distance.

## From a wave record to its moments

The calibrated projected tangent wave has initial amplitude one at a single projected vertex i and previous slice zero. Let αₙ repeat 1+η, 1+1/η, 1+1/η, 1+η, with 6β subtracted from each value. Here η=1.003521721648241 and β=.04 κ₀ ε², κ₀=.20890894205034952. This uses the exact marginal relation with those two decimal calibration constants. The microscopic and projected linear responses are derivatives at the unperturbed checker. No finite-amplitude launch outside the affine regime is assumed.

    P₋₁=0,   P₀=I,     Pₙ₊₁=(αₙ I+βB)Pₙ−Pₙ₋₁.

The measured series is yₙ=(Pₙ)ᵢᵢ. Set f₀(n)=yₙ. Symmetry and the recurrence imply

    fₖ₊₁(n) = [fₖ(n+1)−αₙ fₖ(n)+fₖ(n−1)]/β,
    fₖ(−1)=0,     fₖ(0)=aₖ.

The triangular inversion recovers one new moment per tick if the gains, clock phase and coefficients are known. The blind aspect is the absence of m, s, q and all labels. Calibration is additional information. If each observed sample has absolute error at most δ, an upper bound on the kth moment error is δ[(2+max |αₙ|)/β]ᵏ. The decoder uses the first odd coefficient above one while this error bound stays below one. It then requires a unique b≤s consistent with the second moment and retains all candidate d consistent with the error intervals. It stops with a prediction only when the set is a singleton.

A deterministic seed generated errors with random signs and magnitude .999 × 2⁻ᵖ. For p = 53,128,256,512 respectively the resolved counts out of 74 were 12,29,65,74 at ε=1, then 2,17,41,65 at ε=1/8 and 0,12,26,53 at ε=1/128. All returned answers agreed with the hidden parameters. These are conservative decision counts, not necessary precision thresholds. The bound can force abstention even when the two possible raw records are readily distinguishable.

Repeated projection at every tick is an essential distinction in this local test. A component-uniform microscopic impulse at ε fixed has six disjoint unit translations of norm one, for s≥3. Its full second adjacency moment is six. After contraction and projection the value is 2+4/b. The strong Laplacian annihilates the initial and final test vector. Consequently the difference in the normalized second wave return under free microscopic release is exactly 4β²(1−1/b). The six microscopic checks in [controls.py](controls.py) confirm this, giving .00022345188 at m=25,s=5,q=1,ε=1. At b=1 the short moves preserve the entire projected space, and the free microscopic restriction agrees to every tick.

## The same impulse at two observation durations

For two deterministic records with adversarial absolute error δ on each sample, a worst-case decision is possible precisely when their maximum absolute difference is greater than 2δ. The intervals otherwise overlap at every sample, permitting an identical reported record. Here “p bits” means δ=2⁻ᵖ in the fixed output units, with exact model calibration. It is unrelated to the precision required inside a simulator.

The primary 40-tick comparison used current amplitude one. At ε=1/128 the known s=35 pair with d=5,7 requires 157 bits in that convention. The duration comparison uses an initial displacement ε and previous zero in both windows to keep the fixed-time limit finite. At ε=1/128 the maximum difference over ticks zero through 40 is 1.70200515 × 10⁻⁴⁹, so 164 bits are necessary and sufficient for this pair. At tick 5,120 the gap is 3.94624789 × 10⁻⁶. At this one sample 19 bits suffice and 18 do not.

[duration.py](duration.py) computes the longer record by averaging over the coherent cell spectrum. All counter harmonics r are included. For each r the magnetic period is n=d/gcd(d,r). The transverse operator is diagonalized on n X sites for each reduced X and Y Fourier phase. Y phases translated by 2π/n give the same spectrum, contributing multiplicity n. Add all W harmonics. A trace divided by the component size gives the response at one site. At ε=1 this agreed with the independent 40-tick impulse polynomial to 1.50 × 10⁻¹⁵ absolute.

For spatial eigenvalue λ of 6I−B let t=.04 κ₀ε²λ, x=1+η−t, y=1+1/η−t, and M=2+η+1/η. The four-tick transfer has upper left entry a=(xy)²−2xy−x²+1 and trace 2−2u, with

    u = t(M−2−t)[2M−(M+2)t+t²]/2.

The response at T=8 after N=10/ε four-tick periods is

    ε[a Uₙ₋₁(1−u) − Uₙ₋₂(1−u)]   with n=N,

where U is the Chebyshev polynomial of the second kind. [certify.py](certify.py) uses exact rational arithmetic to evaluate the trace through degree 60 in λ. It uses the identity

    Uₖ(1−u) = Σⱼ binom(k+1+j,2j+1)(−2u)ʲ.

An absolute coefficient bound evaluated at |λ|=100 has |x|,|y| bounded by three after replacing signs by absolute coefficients. Thus the absolute coefficient sum of a at that radius is at most 109. If u₊ is the absolute coefficient sum for u, N√(2u₊)<60 for every tested ε. Indeed t is bounded there by 4κ₀ ε² and the remaining positive majorant is largest at ε=1. For the Chebyshev sum, Uₖ(1+u₊)≤(k+1) exp(k√(2u₊)) follows by summing its real exponential representation and using arcosh(1+u₊)≤√(2u₊). Since λ lies in [0,12], the discarded tail per record is bounded by

    10 × 110 × 3⁶⁰ × (12/100)⁶¹ < 3.16 × 10⁻²⁵.

The code also computes the exact rational short-window gap. All thirteen dyadic scales through 1/4096 passed the fixed-time 19-bit test with the remainder included. The result applies to deciding between the two named candidates in the prescribed arithmetic. It does not certify robustness to an unknown gain, arbitrary initial errors or calibration drift.

## A single continuum sample and its limits

As ε→0 at T=8 define A=.08 M(M−2)/.64 and C=10[a(0)−1]. Then the limiting response at λ is C sinc(8√(Aκ₀λ)), where sinc(x)=sin(x)/x and sinc(0)=1. At general time T replace C by (T/.8)[a(0)−1] and 8 by T. The graph mean of the power series is an entire function of T. Equality of two such functions would give equality of all spatial moments by Taylor coefficients, hence of all adjacency moments and the recovered triple. Distinct triples therefore have isolated coincidence times. The union over countably many pairs has measure zero. This is exact almost-every-time identifiability. It is not a finite algorithm for searching an unbounded catalog.

There is no uniform positive separation at any fixed duration or even on a bounded interval. For arbitrarily large L choose distinct large odd primes p,q exceeding L² and take s=pq. Coherent worlds with d=p and d=q have identical returns through power L because neither visible windings nor nonzero enclosed areas divisible by p or q are then possible. The spatial operator norm is bounded by 12, so the uniformly convergent sinc series gives arbitrarily close bounded-time records while d differs.

For a finite test [limit.py](limit.py) compared the 65 connected types used earlier. A first 40-power upper bound of 2.65 × 10⁻³³ was too loose to separate the closest two triples. Keeping the same duration and catalog we raised the cutoff to 60. The alternating tail per sample is at most C(64Aκ₀ × 12)⁶¹/123!, below 1.10 × 10⁻⁶⁹. The closest distinct capacities were 27 and 35 at (s,b,d)=(27,1,27) and (35,1,35), separated by 3.312747 × 10⁻²⁷. The closest distinct triples were (27,1,1) and (35,1,1), separated by 2.41937 × 10⁻⁴¹. The certified minimum bit budgets at T=8 are 89 and 136 respectively, using the same worst-case criterion. The exact rational calculation treats the stated decimal calibration values as definitions. Residual errors in a real experiment could dwarf these separations.

## Reproduction

Run sh replay.sh with Python 3, shasum and an LP64 LAPACK library. Retain the [R123 spectral helper](../../round123/selection/modes.py) and [R117 solver](../../round117/species/eig.py) for the independent floating spectral calculation. The replay checks the design files, regenerates all measurements and verifies seven JSON files. Floating-point checksums may vary across operating systems. Hashes test local file consistency and do not establish independent chronology.

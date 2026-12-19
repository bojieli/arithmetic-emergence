# R718 · When primitive relabeling gives one effective speed

**A primitive walk on all 125 labels can give a common speed for every positive list of bond stiffnesses.** There are two routes in one spatial dimension. A balanced tour gives an exact common coefficient in a periodic homogenization limit. An irreducible random walk gives the same limit almost surely. The graph supplies the possible moves. The spatial reassignment rule and the separation of scales are extra assumptions.

The limitation is concrete. A short repeating word using both noncommuting generators leaves speeds from .556 to 1.062. In two dimensions even identical stiffness histograms on every label in every direction can give different speeds. Spatial correlations determine which bond configurations can accommodate a smooth wave. Transporting the fields themselves across noncommuting links can remove most of the low-energy fields.

## Setup

Use a chain with one real field per g in H₅ at each microscopic position j. The group law on triples modulo five is

    (x,y,z)(a,b,d) = (x+a,y+b,z+d+xb).

Let X=(1,0,0), Y=(0,1,0). Their right shifts and inverses define the connected four-edge graph Laplacian M=L/8. This is the 125-label sector of the original model with W uniform. Left translations commute with M and preserve the pointwise quartic U. Use unit inertia, the unscaled U and additional nearest spatial bonds of energy per site

    ½ Σ_g b(pⱼ g) |(uⱼ₊₁,g−uⱼ,g)/h|².

Here b>0 is fixed, and pⱼ₊₁=sⱼ pⱼ for primitive sⱼ in {X,Y,X⁻¹,Y⁻¹}. This permutes a stiffness list and leaves each field on its original wire. Adjacent coefficients are assigned by a generator. The assignment is a property of the background medium, not random time dependence. A particular schedule can break the independent graph translations of the full action. Independent residue sign flips still preserve the diagonal spatial energy. The same periodicity assumption was introduced for five labels in [R719](../../round719/transport/protocol.md). The earlier [R484](../../round484/cone/report.md) included a four-position layered example with prescribed arithmetic inertia and harmonic stiffness.

For the numerical tests use 25 copies of each local speed .45, .65, .9, 1.1, 1.45 from R719, squared to give stiffness and permuted once with seed 718. Their common series speed is

    c* = ( mean_g 1/b(g) )^(−1/2) = .712768189823743.

This value was calculated from the list. The graph alone does not determine it.

## Exact one-dimensional result

For each label the imposed mean gradient ξ permits periodic corrections. Minimize the average of b(pⱼg)(ξ+Δχⱼ)². Any list of gradients with mean ξ is feasible in one dimension. The minimizing flux is constant. Thus the limiting stiffness and linearized spectrum at vacuum amplitude one are

    B_g = 1 / mean_j [1/b(pⱼg)],
    squared frequencies = eig[ M + k² diag(B_g) ].

The potential survives at order one, because bounded gradient energy with positive stiffness forces differences across a fixed spatial period to vanish as h goes to zero. The O(h) field correctors do not alter leading inertia or the potential. The Bloch argument below makes this explicit for the small-amplitude spectrum. Nothing here asserts homogenization of arbitrary nonlinear long-time dynamics.

Equal occupation of every offset pⱼ suffices for all B_g to agree. It is also necessary **for equality for every stiffness list**. Choose a compliance that differs from one only at the identity. The mean seen by g then records the fraction of offsets equal to g⁻¹. A particular list can of course give equality accidentally. More generally any occupation converging to the uniform distribution gives one common coefficient for every fixed list. A fixed primitive generator has order five. It cannot access more than five offsets. A repeated word of length m has at most 5m offsets because its period product also has order at most five.

### A primitive Hamiltonian tour

Use the following 25-step word where lower case means inverse.

    XXXXYXXXXYXXXXYXXYxxxyxYY

The prefix positions visit every (x,y) once. Its net element is central (0,0,3). Repeating five times visits all central coordinates in each fiber before closing. The central accumulation makes the noncommuting generators useful here. [find.py](find.py) obtains this word by search without consulting b.

| Repeating word or tour | Period | Number of distinct effective speeds | Slowest | Fastest |
|---|---:|---:|---:|---:|
| X | 5 | 23 | .551021 | 1.042838 |
| XY | 10 | 25 | .555814 | 1.061968 |
| Hamiltonian tour | 125 | 1 | .712768 | .712768 |
| All directed edges | 500 | 1 | .712768 | .712768 |

The XY step pattern uses generators of the full group yet samples only 10 offsets. Access to every residue through some path is insufficient for a particular path.

### Spatial disorder without a designed tour

Choose each primitive step independently with equal probability and start uniformly. The finite walk is irreducible because X,Y generate the group and has uniform stationary law because each left shift is a permutation. Aperiodicity follows from backtracking and the five-step return. The occupation converges almost surely. The one-dimensional static effective coefficient of an increasingly long segment is therefore c*² on every label. Fixed unequal probabilities also suffice when the support generates the group. No exact equality holds on short samples. The argument uses fixed spatial disorder, separated from the dynamical evolution.

For a finite stationary sample of length n, expand centered compliance 1/b−mean(1/b) in eigenvectors of the symmetric left walk. Let wᵢ be squared projection divided by 125. Summing lag covariances gives the exact variance of mean compliance,

    Σᵢ wᵢ [ n(1+λᵢ)/(1−λᵢ) − 2λᵢ(1−λᵢⁿ)/(1−λᵢ)² ] / n².

The unit eigenvalue has zero weight and is omitted. This is the same for every label since right translations commute with the left walk. The variance times n tends to 4.849157. The numerical comparison uses 1000 independent walks, each shared by all 125 labels.

| Bonds | Predicted compliance RMS | Measured | Speed RMS | 95th percentile worst label speed error |
|---|---:|---:|---:|---:|
| 32 | .37735 | .37689 | .07153 | .30061 |
| 128 | .19316 | .19297 | .03538 | .13801 |
| 512 | .09714 | .09683 | .01758 | .06404 |
| 2048 | .04864 | .04868 | .00882 | .03179 |
| 8192 | .02433 | .02439 | .00442 | .01554 |

The speed errors concern the finite segment's static series stiffness. A wave with wavelength shorter than the scale needed for averaging need not travel at this speed. Even a common limiting coefficient does not remove higher dispersion or give a common fastest microscopic signal.

## A counterexample from correlations

On a square grid assign layers by j=x+y modulo 125 in lattice units. For each label g put uⱼ=b(pⱼg) on outgoing x bonds and vⱼ=b(pⱼ₊₁g) on outgoing y bonds. Both lists have the exact same histogram on every label. Every spatial step advances both schedules by a primitive generator. At fixed j the two directions differ by one primitive move.

For macroscopic gradient (a,d) a periodic corrector depending only on j suffices by translation symmetry along the layers and convex averaging. Its forward increments zⱼ in both directions must coincide, with mean zero. Minimize the mean of u(a+z)²+v(d+z)². Completing the square and imposing the constraint gives

    effective cost = K(a−d)² + T[Ua+(1−U)d]²,
    K=mean uv/(u+v),  T=1/mean[1/(u+v)],  U=mean[u/(u+v)].

These quantities depend on the joint distribution. The directed consecutive pairs of a Hamiltonian tour are a strict subset of the primitive edges. Right translation by g changes which directed pairs occur. The resulting label-wise principal speeds are

| Wave direction | Minimum | Maximum |
|---|---:|---:|
| x | .836993 | .846449 |
| y | .839059 | .845901 |
| (1,1)/√2 | .822879 | .843659 |
| (1,−1)/√2 | .841086 | .859800 |

The same counterexample embeds in three dimensions by extruding the layers along a third axis, with a uniform third-axis stiffness and zero wave number on that axis.

A repair exists for this geometry. Traverse every directed left-generator edge once by a 500-step Euler circuit. Right multiplication permutes those edges, giving every label the same joint distribution for arbitrary b. The shared squared-speed tensor has diagonal .710184 and off-diagonal −.015987, hence principal speeds .833185 and .852156. It is common but anisotropic. More generally a stationary ergodic walk with independent primitive increments gives these joint statistics in the large-sample limit for uniform step probabilities. Matching nearest pairs would not by itself fix general multidimensional networks with longer-range correlations.

There is also a simple three-dimensional design with **isotropic** common speed. On each bond in direction i use the balanced tour indexed by that coordinate alone, using the same list b on every axis. For each g the sum of three one-dimensional correctors produces a constant flux separately in each direction and so solves the full divergence equation. The tensor is c*²I. This chooses the directional schedules independently. It is a stronger preparation assumption than a single site relabeling shared by every axis.

## Bloch checks on all 125 labels

At fixed momentum k, take a period of m layers and physical width mh in the chain, or m increments of either coordinate in the square case. On layer amplitudes define Dᵢ=e^(ihkᵢ) shift−I with the same forward layer shift for both axes in the square problem. In label g the scalar spatial Bloch operator is

    L_g=Σᵢ Dᵢ* diag(bᵢ,g) Dᵢ / h².

The complete operator is the direct sum of those blocks plus M at every layer. For a fixed period count m, the zero-phase lowest scalar eigenvector is constant and simple by connectivity. Expanding the phase and periodic eigenfunction through first order in h gives the exact quadratic cell minimization above. The scalar eigenvalue has an even expansion by conjugation. All higher bands grow as h⁻². The limiting overlap between lowest scalar eigenvectors of any two labels is one after fixing phases, giving precisely the original M in the limiting low bands.

### Numerical enclosure for the large Bloch matrix

The Hamiltonian-tour fiber has 15,625 components. Solve its 125 scalar Bloch problems independently, retaining normalized lowest modes v_g with eigenvalues l_g. Project onto those 125 modes. Write W_ij=vᵢ* vⱼ, and ⊙ for entrywise multiplication. The projection has matrix K=diag(l)+M⊙W. Its coupling to the omitted complement has squared norm

    r² = λmax[(M²)⊙W − (M⊙W)²].

This comes from inserting I−projection between the two M factors. The complementary diagonal block is bounded below by

    L=min(b) Σᵢ [2 sin(π/m−h|kᵢ|/2)/h]²,

since the unweighted shift is diagonal in layer Fourier coordinates, all nonconstant modes satisfy that lower bound when h|kᵢ|<π/m, and M is positive semidefinite. The second scalar eigenvalue bound follows by min-max, even though the retained scalar vector at nonzero k is not constant. For L>λmax(K), the first 125 true eigenvalues sorted in ascending order are bounded above by those of K, and each is lower by at most

    radius = r²/[L−λmax(K)].

Indeed the Schur correction at those frequencies is positive semidefinite and bounded by this radius. Equivalently use a block quadratic-form lower estimate absorbing the cross term into L−λmax(K). This estimate concerns exact matrices. Displayed numerical values use floating-point algebra without interval rounding.

With |k|=.8, the table reports maximum squared-frequency deviation of K from the predicted cell spectrum. The last column compares the finest K to a shared coefficient chosen to match the trace. With a fixed M, matching the trace is necessary for an exactly shared squared-speed spectrum.

| Geometry | mh=1 | mh=.25 | mh=.0625 | Finest enclosure radius | Finest shared error |
|---|---:|---:|---:|---:|---:|
| X-only chain | .007716 | .000458 | .00002843 | 5.85e−9 | .13951 |
| Full tour chain | .000273 | .0000162 | .000001008 | 2.05e−10 | .000001008 |
| 2D layers along diagonal | .000211 | .0000128 | .000000798 | 7.63e−11 | .005338 |
| 2D layers along x | .0000574 | .00000356 | .000000222 | 3.86e−11 | .001953 |

For X-only the complete 625-dimensional eigensolve also gives the low spectrum directly. Deviations from K lie within the stated enclosure at all five periods. On the finest grid the largest direct deviation was 1.06e−9. The correlation counterexample's discrepancy from the shared cone persists while its independent cell prediction converges quadratically.

## Moving fields across links is a different model

Suppose a stiff bond instead compares u at the next site with a permutation of u at the present site. On a chain a local frame change along the chain can remove this permutation, and if the changes are left translations the original onsite potential is preserved. The frame may acquire nontrivial boundary twist over a period. Equivalently one may enlarge the period to close it. A diagonal coefficient in the physical frame then becomes the relabeling already analyzed. If the coefficient was scalar to begin with, a pure frame change cannot create an averaging effect.

In two dimensions assign constant transport by X and Y on their respective axes. A zero-cost field must be invariant under the commutator around a square, a central shift of order five. This leaves only 25 independent values. Real-space transport on a periodic 5×5 grid has exactly 25 zero eigenvalues and a next dimensionless eigenvalue 1.03355, confirmed by spatial Fourier blocks of size 125. The one-axis periodic test has 125 zero eigenvalues. In the two-axis example the excluded sectors rise to order h⁻², so calling the survivors a common cone for all 125 modes would be misleading. Positive heterogeneous weights cannot restore the missing kernel.

## Interpretation and replay

There is a route to common propagation without choosing the speed list to satisfy a constraint. It requires a spatial mechanism that mixes labels sufficiently within a wavelength in a geometry compatible with the flux constraints. Noncommuting steps alone guarantee neither equal occupation nor equivalent spatial geometry. The original arithmetic labels do not select the schedules, the diagonal bond law, the fast spatial scale or the random-walk probabilities. This mechanism is spatial homogenization with quenched assignments. It does not demonstrate dynamical locking of speed parameters under the nonlinear orig force.

Run `sh replay.sh` from this directory with the R408 clocks Python environment. cell.txt (`cell.txt`) contains the walk and edge tests, randomwalk.txt (`randomwalk.txt`) the disorder experiment and bloch.txt (`bloch.txt`) the dispersion checks. Only local CPU was used. The comparison with R719 uses its specified speed values. No nonlinear R719 output was needed.

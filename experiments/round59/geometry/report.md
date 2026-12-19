# Can a low-energy observer recover geometry?

**Extended axes can be counted when the accessible scales separate. Microscopic connectivity is underdetermined even with perfect data.** Two connected graphs on the same vertices have identical operators below a fixed cutoff while differing in the outcome of a rectangular path. A second construction hides distinct graphs from every bounded-energy experiment in the continuum limit.

## What is measured

Use the positive spatial operator of [round 52](../../round52/universal/report.md),

    D = H⁻² L₅ + κ L₁,    κ = 1/4,    H = 1/4.

Each positive Laplacian sums 2I − T − T⁻¹ over unit shifts for L₁ and fifth powers for L₅. X increments x. Y increments y and adds x modulo five to a counter z. Other axes commute and leave z unchanged. Each spatial period is 5N microscopic steps of length H/5. We supply the graph dimension as an experimental variable. We ask which aspects can later be inferred from a restricted signal.

The observer gets a scalar trace K(s) = Tr exp(−sD) up to a common factor, with calibrated diffusion parameter s. This is the mean diagonal return times the vertex count. The input contains no coordinates, mode labels or total site count. Computing this signal requires either a diffusion experiment or access to spectral data. A real nonlinear wave trace about zero does not directly give K because the derivative of the logarithmic force is singular there. A constant additive mass would have to be removed. No inference about spontaneous dimensional selection follows.

## Exact ambiguity on the same vertices

Replace x in the Y counter update by the periodic function f(x) with five entries (0,1,0,1,2). The original uses (0,1,2,3,4). Both graphs are connected since a unit rectangle changes z by a nonzero residue. Every fifth power preserves z. Every counter-independent field obeys the same full equation on both graphs, including its pointwise nonlinearity and leapfrog time update, if both starting slices are counter-independent.

For either graph, every adjacent difference of f is nonzero modulo five. In a nonzero counter harmonic, the two orders of X and Y shifts differ pointwise by a phase with chord length at least c = 2 sin(π/5). For any unit vector v in that harmonic, put a = ‖(X−I)v‖ and b = ‖(Y−I)v‖. Both XYv and YXv lie within a+b of v by unitarity. Hence

    c ≤ ‖(XY−YX)v‖ ≤ 2(a+b)
    ⟨v,Dv⟩ ≥ κ(a²+b²) ≥ κc²/8 = 0.043186…

The harmonic decomposition is exact for D. Below 0.04 both spectral projectors and both restricted operators therefore coincide, even with eigenvectors available. This is a spatial spectral statement. General nonlinear low-mode evolution need not stay below the cutoff, but the entire counter-independent sector remains invariant.

A rectangle of width two and height one from x=0 changes z by two in the original and zero in the modified graph. Independently, exact counts of closed weak-edge walks of length six per vertex are 232 throughout the original XY factor and (236,240,240,236,232) by starting x residue in the alternative. The mean differs. Extra commuting axes preserve the difference by the binomial expansion of the Cartesian adjacency since shorter return counts agree (no unit square closes, and odd walks cannot return at these lengths). The edge weights distinguish weak and strong edges. Thus these weighted graphs are nonisomorphic. A measurement above the cutoff could distinguish them. This comparison relaxes the prior that the update is exactly x, which is the premise at issue in trying to infer it.

## Why the full bounded-energy limit needs a separate test

In round 52, fixed positive internal gaps survive as H tends to zero. The preceding fixed cutoff cannot hide them from every bounded-energy probe. Instead attach a six-vertex graph F at each vertex, replacing D by

    D ⊗ I₆ + H⁻² I ⊗ L(F).

Take either the triangular prism or the complete bipartite graph K₃,₃. Both are connected and three-regular. They have respectively two and zero triangles, with Laplacian spectra (0,2,3,3,5,5) and (0,3,3,3,3,6). The product graphs have different triangle counts. On the normalized uniform fibre the observed operator equals D exactly. Every orthogonal mode costs at least 2/H². Any fixed spectral cutoff eventually gives the same entire observed operator in both models. For normalized states of bounded form cost C the squared norm off that fibre is at most CH²/2. For equal field values on each fibre the nonlinear equation is identical using per-site amplitudes. This second counterexample allows additional microscopic states and links. It does not prove equivalence of arbitrary probes above the hidden gap or of all models under a fully specified graph prior.

## Scalar trace measurement

The [frozen test](protocol.md) uses d(s) = −2 log₂[K(2s)/K(s)]. For a continuum quadratic dispersion the integral over d unbounded momenta is proportional to s^(−d/2), giving d(s)=d. Here quadratic dispersion near zero follows from expanding the sines of the neutral spatial modes. The approximation requires internal excitations to be suppressed while many spatial momenta remain available. At very late times only the constant mode remains and d(s) tends to zero. The scalar trace at finite s weights every energy. A separate strict cutoff test follows below.

Require three consecutive values among s = 16,32,64,128 within 0.15 of one common integer from two to four. At N=512 the equal-sided tests gave

    axes       16       32       64      128    decision
      2      2.560    2.008    2.000    2.000       2
      3      3.583    3.009    3.000    3.000       3
      4      4.606    4.009    4.000    4.000       4

All nine equal-sided cases with N=64,128,256 returned undecided. For example the three-axis N=256 readings were 3.583, 3.009, 2.994 and 2.694. Replacing one extra axis of N=512 by N=16 gave decisions 2 and 3 for three and four total axes respectively. These are the counts of long directions. A plateau alone cannot exclude shorter directions. This is a deterministic noiseless test under a specified quadratic dispersion, with no statistical error bars. Unequal diffusion constants also change the apparent accessible lengths.

### Strict cutoff audit after the primary test

Using only eigenvalues below 0.04 makes the two XY rules exactly indistinguishable. We enumerated the neutral spectrum inside that cutoff. At N=512 the three-axis slopes for s = 32,64,128,256,512,1024 were 1.633, 2.471, 2.939, 2.994, 2.694 and 1.232. The three-reading criterion fails even when scanning this later range. At N=2048 the same readings were 1.708, 2.531, 2.951, 3.000, 3.000 and 3.000. All equal-sided dimensions satisfy the tolerance at s = 128,256,512 for N=2048. This larger size and later interval are exploratory. The original fixed window would miss them. Suppression of omitted states requires s times the cutoff to be large, while avoiding the discrete lowest-mode regime requires s small relative to the squared physical side. These competing requirements explain the missing plateau.

## Replication and checks

Run `python3 run.py` using the standard library on CPU. The script checks the protocol hash. The adjacent JSON gives traces, individual slopes, cutoff results and walk checks. Two runs reproduced the same bytes. The late-time diagnostic range was extended from 1024 to 4096 because the largest full-trace grid still showed finite excited contributions at 1024. The fixed decision window was unchanged.

For a commuting direction the eigenvalue at micro momentum k is 4H⁻² sin²(5k/2) + 4κ sin²(k/2). The neutral XY trace is the product of two such sums. In counter harmonic q≠0, Bloch reduction to five x residues gives a weak adjacency with diagonal 2 cos(v+2πqi/5) and cyclic off-diagonals exp(±iu). Expansion of its determinant gives the polynomial

    r⁵ − 10r³ + 5[3−2 cos(2πq/5)]r − 2 cos(5u) − 2 cos(5v).

For each pair 5u,5v = 2π(i,j)/N the long-step energy is 4H⁻²[sin²(πi/N)+sin²(πj/N)]. Add κ(4−r) for each root. There are five equivalent y momenta and paired q,−q. The script bisects on monotone intervals, checks numerical roots by independent determinant expansion (maximum residual below 2×10⁻¹³), and verifies a one-cell trace against a direct positive walk expansion. Terms with s times the long energy above 90 are dropped only in the magnetic sum, costing at most 100N² exp(−90) in absolute XY trace. The hard cutoff uses direct enumeration of neutral modes including sign and permutation multiplicities. Six fibre spectral moments are independently verified by integer matrix powers.

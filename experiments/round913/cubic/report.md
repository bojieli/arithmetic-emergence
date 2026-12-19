# R913 · One deterministic rotor on a cubic lattice

**The bond assignment of R907 extends to three physical dimensions.** With one shared 250-step rotor word it gives exact cubic symmetry for every label at every even period. Every long-wave curvature speed converges to a common value in the following interval for the R718 stiffness list.

    0.8784655059 < speed < 0.8784655286

These limits on the continuum value are verified by rational arithmetic (`exact.txt`). The tempting 3D continuation of the planar determinant formula lies strictly below the interval. Placing one common rotor offset at each vertex instead leaves the positive diagonal speed below .810 and a transverse speed above .919, despite using the same rotor and folding length.

[Protocol](protocol.md). This is a mechanism for averaging static coefficients. The spatial geometry, bond assignment, loading scale and phase synchronization are supplied. No claim is made that the orig potential generates these rules.

## Construction and symmetry

Use [R734](../../round734/local/report.md)'s deterministic walk on H₅. At each visited offset emit its index, toggle its bit, and multiply on the left by Y if now one or X otherwise. Starting at identity with all bits zero gives 54 transient steps followed by the recurrent word q of length 250. Each offset appears twice and each outgoing positive generator is used once at that offset. Index q cyclically. The arithmetic list has 25 copies each of .45², .65², .9², 1.1², 1.45² in its R718 permutation. Denote its arithmetic and harmonic means by A=.9495 and H=.5080384924.

On a cube of side n=2m in sites let s denote a residue from 0 to n−1. Set

    f(s)=min(s,n−s),      g(s)=max(f(s),f(s−1)),
    p_i(x)=q[f(x_i) + Σ_{j≠i} g(x_j)].

A positive i bond assigns stiffness b(p_i(x) a) to internal label a and compares the same label at its ends. Along the bond's own axis the rotor phase advances or reverses by one, including at folds and seams. Every such line obeys primitive adjacency. Along other axes successive offsets need not be primitive. Different outgoing bonds at one vertex may carry distinct offsets.

Under x_i→1−x_i the i-bond starting coordinate maps to −x_i, leaving f unchanged. The other bonds transform by the vertex reflection, leaving g unchanged. Coordinate permutations also preserve the rule. The cubic group acts trivially on labels, forbidding off-diagonal spatial entries and forcing equal diagonal entries for every label and internal block. This imposes isotropy of the rank-two long-wave curvatures. Higher dispersion terms can still have directional dependence.

## Limiting cell

Inside any octant reflect the decreasing axes to make the folds ascend. On a descending axis the extra step in g compensates for the reversal of the outgoing endpoint of that axis's bond. In reflected coordinates the three outgoing coefficients are identical and depend only on x+y+z, up to an overall phase. Minimizing with respect to the one common diagonal increment gives the harmonic stiffness along the diagonal and the arithmetic stiffness on the perpendicular plane. Therefore each octant has the same reflected tensor

    D = A I + (H−A) 11ᵀ/3.

Each label has the same D because the complete recurrent word has uniform visits. To pass to the piecewise continuum tensor, take smooth periodic potential trials and add h times the local periodic correctors times the local slopes, cutting them off in thin strips near octant boundaries. All local phases come from a finite set. At fixed strip width the interior cost converges by periodic averaging and the cutoff-derivative terms tend to zero. Then send the strip width to zero. The lower bound uses periodic divergence-free flux trials with curls of similarly localized microscopic potentials. Every mean-zero solenoidal periodic flux has a periodic vector potential on the dual grid by Fourier inversion at nonzero frequencies. The cutoff goes inside the curl. This yields the matching complementary bound just as in [R907](../../round907/rotor/report.md). Uniform bounds on stiffness keep the strip terms controlled.

With physical period 2.5 and h=2.5/n, the discrete mass term does not change the common limit. To see this, scaled displacement correctors for all labels approach the same continuum displacement in mean square. Any common smooth near-optimal trial yields such an approximation by the preceding argument, strict convexity controls the gradient difference, and scaled Poincaré bounds the displacement difference. Their common part is annihilated by M−μI when multiplied by an internal eigenvector of the right-hop Laplacian M at mass μ. The remaining contribution and re-equilibration vanish by the spatial spectral gap. Specifically let Q be the maximum label mean-square difference of h times the independently relaxed displacement from one common field. The block curvature error against compression of the independent-label coefficients is bounded by

    μ_max Q / (1−μ_max/γ),     γ=4 min(b) sin²(π/n)/h².

This is the [R907 residual estimate](../../round907/rotor/report.md), valid for γ>μ_max=.90451. Here γ≥1.262 for n≥16. The order of limits takes wave number to zero at each finite n before refining. The speeds are square roots of the k² coefficients in squared frequency. Signal fronts, group velocities of massive modes at rest, and moving nonlinear bodies are different observables.

## Computing the common value

For unit x load the averaged potential correction is odd under reflection at each x fold and even at y,z folds. The continuum cell reduces to a unit octant with fixed potentials 0,1 at the two x faces and zero normal flux at all four lateral faces. The coefficient κ has the bounds

    2∫ J_x − ∫ Jᵀ D⁻¹ J ≤ κ ≤ ∫ (e_x+∇u)ᵀ D (e_x+∇u).

Here u vanishes at the x faces and J is divergence-free with zero normal component at the lateral faces. Integration by parts and completion of squares prove the inequality. Constant potential correction and optimized constant x flux give .73624572≤κ≤.80234617. In 2D planar duality fixes κ=√(AH). In three dimensions the analogous guess (A²H)^(1/3)=.77083635 fails.

[First calculation](continuum.py) uses sine modes along x and cosine modes in y,z for u. Taking corresponding vector modes for J allows enforcing zero divergence frequency by frequency. At cutoff 48 the speed bounds are .878125–.878795. The lower stiffness bound .771104 already excludes the determinant guess. Results (`continuum.txt`).

[Second calculation](polynomial.py) uses tensor products of shifted Legendre polynomials. Singular-vector bases for each univariate derivative reduce projection to independent small constraints for each frequency triple. The potential uses a polynomial space vanishing at both x faces. The dual current has free normal flow on the x faces and vanishing transverse components at their respective boundaries. At each triple projection removes its divergence. Conjugate gradients minimize or maximize the corresponding quadratic functional.

The exact verification does not rely on the floating-point Galerkin solve satisfying the constraints. [exact.py](exact.py) converts the candidate to ordinary shifted Legendre coefficients rounded in units of 10⁻¹¹. For the primal certificate remove the x-constant component of the candidate x derivative, integrate in x and fix the integration constant for zero boundary values. For the dual, differentiate the rounded transverse currents, remove the mean term in each derivative direction and integrate back to zero lateral flux. Integrate the negative transverse divergence in x, allowing the candidate's x-independent flux term. Check both boundary values and divergence using integers and exact polynomial derivatives. The squared norm of a product mode with indices i,j,k is 1/[(2i+1)(2j+1)(2k+1)]. This gives exact rational trial energies for the decimal stiffnesses.

| Legendre order | Lower κ | Upper κ |
|---:|---:|---:|
|3|.77143819|.77260069|
|8|.77168075|.77172828|
|16|.77169943|.77170423|
|32|.77170144|.77170190|
|64|.77170164|.77170169|

Entries rounded outward. The full fractions (`exact.txt`) certify the speed interval above and κ³>A²H. The same floating-point solvers also enclose the known 2D value at every reported cutoff. Legendre checks (`polynomial.txt`). The limiting excess over isolated series stiffness is κ−H≈.26366317.

## Original lattice tests

[grid.py](grid.py) retains the m³ sites inside one octant and solves the three-dimensional lattice corrector using odd and even reflection conditions. Inversion of the homogeneous discrete Laplacian by sine and cosine transforms preconditions the iteration. The final residual's inverse-Laplacian squared norm divided by min b bounds the stiffness error. It is below 5×10⁻¹⁰ on all tested grids. [verify.py](verify.py) independently uses R725's full periodic solver, checking every label at n=8,16 and five at n=32. Maximum principal stiffness difference in those full solves is below 7×10⁻¹⁴ for the bond fold. Every stiffness matches its reduced calculation within 10⁻⁸.

| Side | √mean label stiffness | Label speed range | Worst compressed branch departure | Finite-period bound on worst departure |
|---:|---:|---:|---:|---:|
|16|.881125|.68485–1.11297|6.117%|2.95–9.39%|
|32|.880047|.72189–1.02032|3.732%|2.18–5.31%|
|64|.879256|.77973–.96934|2.269%|1.43–3.12%|
|128|.878824|.82040–.94967|1.785%|1.30–2.28%|

Primary records (`grid.txt`), additional n=128 full-label run (`extra.txt`). Compressed branch discrepancies compare to the neutral speed using just the independently homogenized tensors. The finite bounds include graph coupling and solver uncertainty through Q above, enlarging its square root by the residual-based scaled displacement bound. These finite lattice computations use floating point. They show that a mean already near the target can conceal appreciable branch differences.

At n=500 the five specified labels 0,25,50,75,100 have speeds .878221, .878501, .878513, .878464, .878228. Each lies within .00025 of the limiting interval. This is a subset check with a half-cell matching a complete rotor cycle. It cannot certify all branches at n=500. Deep records (`deep.txt`).

## What fails without coordinated bond phases?

For p_i(x)=q[Σ f(x_j)] shared across all outgoing axes, reflection changes the coefficient on a reversed bond by one step. Let u_i take the current or next coefficient according to each reflection. The reflected local tensor is obtained by minimizing the common diagonal increment. With averages over rotor phase, w=1/Σ u_i and m=mean(w u),

    C = diag(mean u) − mean(w u uᵀ) + m mᵀ/mean(w).

Undo the sign reflections on each tensor. All labels produce the same tensors because every ordered positive edge occurs once. The harmonic and arithmetic matrix bounds across the eight octants place the positive diagonal speed at most .809570 and a transverse speed at least .919045. Control calculations (`verify.txt`). At n=16 the direct mean-tensor principal speed gap is 12.95%. The no-fold diagonal layout gives √H and √A. The separable layout using a single phase depending on the bond's own coordinate gives √H on all axes. All three controls use the same rotor word.

The successful construction therefore uses one common deterministic source of offsets plus coordinated axis reflections, bond-specific phase placement and reverse traversal of the word or equivalent playback. The static assignment must be supplied and retained. Cubic symmetry is built into that assignment. The scalar dynamics alone have not been shown to create these phases or coordinate their spatial scaling.

Run `sh replay.sh` in this directory with clang++ and the R408 Python environment. Replay reproduced the nine primary numerical files byte for byte. The additional all-label side 128 sweep is included in the replay script.

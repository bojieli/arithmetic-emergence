# R907 · One shared rotor in a plane

**A single deterministic R734 rotor suffices for a common isotropic limiting curvature, given a specific mirror-symmetric rule for assigning bond phases.** No line-specific seeds or random steps are required. The limiting speed is .83338926 for the production list. The first assignment I tried fails. Using the same offset on both outgoing bonds leaves at least 13.05% neutral anisotropy even as the grid is refined. A one-step adjustment on selected bonds changes that conclusion.

[Original protocol](protocol.md), [follow-up after the failure](extension.md). [R734](../../round734/local/report.md) established rotor balance and a separable construction. [R889](../../round889/plane/report.md) gave the independent-line limit .8474, alongside an example where each line has the right walk law and cross-line correlations still prevent isotropy. Here the layout has nonzero compatibility cost and strong transverse correlations. Square symmetry is intentionally imposed in the successful rule.

## Construction and comparison

Use the R734 rotor on H₅ starting at the identity with one zero bit at each of 125 offsets. Emit the current offset and toggle its bit, then move by +Y on one and +X on zero, multiplying on the left. The full-state recurrence detector finds a transient of 54 followed by a cycle q of length 250. Each positive directed edge is used once per cycle. Indices of q below are cyclic. Use b(q(j)g) from the R718 stiffness list at each prescribed bond, comparing the same internal label g at neighboring spatial points. A=mean b=.9495, H=1/mean(1/b)=.50803849.

A square cell has even side n=2m. For residue s in [0,n), define

    f(s) = min(s,n−s),       g₀(s) = max(f(s), f(s−1)).

Both rules use the same folded rotor phase and no randomness.

| Rule | x-bond offset starting at (x,y) | y-bond offset starting at (x,y) |
|---|---|---|
| Site fold, primary | q(f(x)+f(y)) | q(f(x)+f(y)) |
| Bond fold, follow-up | q(f(x)+g₀(y)) | q(g₀(x)+f(y)) |

Along **its own** axis each line advances by ±1 rotor index at each step, including the seams. Every line uses primitive steps or their inverses. Across parallel lines there is no such constraint. The successful rule can give two distinct outgoing offsets at one vertex. It is a member of the R830 spatial bond class. The single-site-frame restriction of R734 would disallow this adjustment.

Known controls give context. Synchronized separable x=q(x), y=q(y) allows the two axial correctors to fit together exactly, giving √H=.71277 in every direction. Assigning both q(x+y) gives √H and √A=.97442 on the two diagonals. Using a one-step lag on the y word gives speed .83318514 along the positive diagonal, by positive-edge balance, with no guarantee of isotropy.

## Why the site fold fails

Within each quadrant, reflect physical directions so both phases advance. A reversed spatial edge must be read at the original starting site. Its offset thus shifts by one relative to an unreversed edge. In quadrants where both signs agree the local tensor is

    D = ½ [[A+H, H−A], [H−A, A+H]].

For opposite signs the two lists are u=b(q(j)g) and v=b(q(j+1)g) in the reflected axes. The averaged energy for gradient (a,d) in those axes is

    B(a−d)² + T[U a+(1−U)d]²,
    B=mean uv/(u+v),    T=1/mean[1/(u+v)],    U=mean u/(u+v).

It follows by minimizing over a common periodic increment, as in R718. Every positive directed edge occurs once, and a right translation preserves that edge set. Thus B,T,U are identical for all labels. Undoing the reflection gives E or its axis swap, where

    E = [[.71102835, .01598711], [.01598711, .70934081]].

The large square therefore has four equal-area continuum regions D,D,E and its swap. Its effective stiffness lies between the matrix harmonic and arithmetic means of those tensors by the constant flux and constant gradient trials. These bound the positive diagonal speed above by .78556 and the other diagonal speed below by .89556. Their gap divided by RMS is at least .13058. Calculations (`bound.txt`).

The computed neutral principal gaps for n=32,64,128,256 were 13.99%, 14.10%, 14.20%, 14.39% using the independently relaxed tensors. The 256-cell speed from the average trace is .84292. Averaging the trace obscures the directional failure. Primary results (`study.txt`).

## Why the bond fold succeeds

Reflection x→1−x maps x bonds by x→−x and y bonds by x→1−x. The identities f(−x)=f(x), g₀(1−x)=g₀(x) preserve the coefficients. The y reflection and axis exchange do too, separately on every label. Hence every finite label tensor is exactly isotropic. The physical symmetries act trivially on internal coordinates, so every finite projected curvature matrix is also independent of direction. This says nothing yet about equality of different labels or mass branches.

Away from the two folding lines in each direction, g₀(s)=f(s) on ascending runs and g₀(s)=f(s)+1 on descending ones. On reflecting the grid, the extra step on the transverse phase compensates the one-step shift of the other reversed bond. The two local lists now coincide up to a common phase. The local tensor is always D or its reflection. Every region has determinant AH, independently of label.

For completeness, let J be the quarter-turn matrix. For a symmetric positive planar tensor field C, rotating divergence-free fluxes into gradients and gradients into divergence-free fluxes gives the dual problem with coefficient Jᵀ C⁻¹ J. Average gradients and fluxes transform by the same rule, so the homogenized dual is Jᵀ C_eff⁻¹ J. In two dimensions Jᵀ C⁻¹ J=C/det C pointwise. Here the dual equals C/(AH). The same scaling holds for the effective coefficient, proving det C_eff=AH. Together with square symmetry this gives

    C_eff = √(AH) I = .69453765 I,       speed = (AH)^(1/4) = .83338926.

This value differs from both the series and independent-walk values despite the identical microscopic list. The limiting cost above the isolated series optimum is √(AH)−H=.18649916. The formula concerns the limiting piecewise continuum tensor. Applying continuous duality directly to a finite network without shifting dual bonds would be unjustified.

### Why the limits apply at fixed physical period

Hold physical side P=2.5 fixed with h=P/n. Finite changes at quadrant interfaces need a limiting argument. Inside each quadrant the coefficients are periodic with bounded period 250 and finitely many possible phases. For a smooth macroscopic trial field add h times the periodic cell correctors multiplied by the local slopes, cutting them off at interfaces. At fixed cutoff width the interior energy converges by periodic averaging. Bounded correctors make the cutoff-gradient terms vanish with h, and uniform ellipticity bounds the remaining energy in the shrinking strips. The dual trial starts with smooth divergence-free flux and adds curls of h times periodic flux potentials, with the same strip cutoffs inside the curl. This keeps divergence zero exactly using the square lattice plaquette curl. Such periodic potentials exist for the mean-zero flux errors by the finite Fourier decomposition. Constant means plus smooth curls approximate every periodic solenoidal flux. Taking h to zero first, then closing the smooth trials and shrinking the strips, gives the stated piecewise cell limit by primal and dual inequalities. The argument works for each sign arrangement and for either assignment.

Each label shares this limiting continuum problem. Its centered discrete minimizing displacement scaled by h approaches the same macroscopic corrector in spatial mean square. Indeed any common smooth trial arbitrarily near the limiting optimum gives the preceding upper approximation for each label. The energy difference bounds the squared gradient distance by uniform ellipticity. Discrete Poincaré with bounded h²/[4 sin²(π/n)] gives the claim since the microscopic displacement corrections vanish. Here the common limiting displacement can be nonzero.

For a direction e let z_g be its label corrector in lattice units. In R889's curvature perturbation bound one may subtract any shared function z̄ before measuring

    Q = max_g h² mean |z_g−z̄|².

The reason is (M−μI)v=0 for the mass eigenpolarization v. In the trial u_g=v_g z_g the common part v_g z̄ enters neither graph energy nor graph residual. The squared-speed error from label compression is bounded by μ_max Q/(1−μ_max/γ), with γ=4 min(b) sin²(π/n)/h²>μ_max=.90451 for these sizes. Thus Q→0 suffices even for a nonzero limiting shared displacement. This uses a spatial gap and the k→0 curvature limit as in R881. It does not establish equality of finite-wavelength group velocities or nonlinear clock rates.

## Numerical checks of the follow-up

Full grids (`aligned.txt`) use the R889 periodic solver. A second solver exploits the reflections for x loading. The potential correction is odd across x reflection planes and even across y reflection planes. On an m×m quadrant these impose half-cell Dirichlet boundaries in x and Neumann boundaries in y. A sine/cosine transform inverts the unit Laplacian as a preconditioner. The variational energy error is bounded by the inverse-Laplacian norm squared of the residual divided by min b. The bound is below 5×10⁻¹⁰ in stiffness for the large samples. All 500 full-grid and reduced comparisons through side 256 agree within their bounds. The maximum full-grid discrepancy between axial stiffnesses was 5.2×10⁻¹⁴. Verification (`verify.txt`).

The table uses independent-label solutions, neutral trace speed, maximum speed error of any label relative to the predicted limiting speed, largest mass-compressed speed departure from its own neutral speed, and the R815 W-weighted within-block RMS spread. The final column encloses the actual worst branch departure at P=2.5, including finite coupling and the reduced solver error. These enclosures are evaluated with floating-point arithmetic. Every entry except n is a speed or relative speed measure.

| n | Neutral | Worst label | Worst compressed branch | W spread | Finite-period worst branch |
|---:|---:|---:|---:|---:|---:|
|32|.837337|23.57%|5.10%|2.67%|—|
|64|.835006|13.09%|2.78%|1.99%|—|
|128|.834128|8.65%|1.90%|.844%|—|
|250|.833574|4.84%|1.174%|.646%|.315–2.041%|
|256|.833546|4.68%|1.143%|.636%|—|
|500|.833333|.910%|.198%|.112%|0–.417%|
|1,000|.833355|.317%|.0680%|.0385%|.018–.118%|

All-label large runs (`bulk.txt`), coupling bounds (`finite.txt`). At n=1,000 the scaled mean-square common displacement is .002714, compared to the maximum label-difference norm squared .000112. Removing the common field matters. At n=2,000 the five prespecified labels 0,25,50,75,100 have errors within .0522% of the predicted limit. This is a subset check only. Deep runs (`deep.txt`).

## What was supplied

One recurrent word plus a shared folding coordinate suffice, with no random initial state. The rotor itself moves forward. Using its word backwards on descending runs requires either playback or a reversible traversal mechanism. A physical implementation would need a way to mark the folding length, coordinate phases on adjacent lines, place offsets on oriented bond locations and retain the assignments. Neither a folded phase nor the preferred orientation rule follows from the scalar potential. A no-fold single-site-frame assumption would return to the R734 diagonal obstruction. The result is a deterministic sufficient construction, with its physical origin still open.

Run `sh replay.sh` locally with clang++ and the R408 Python environment. [Primary](study.py), [bond assignment](aligned.py), [reduced solver](deep.py), [large runs](bulk.py), [finite coupling](finite.py) and [comparison](verify.py).

# R281. The four-tick dynamics can read out a Berry phase

**The geometric phase predicted from spatial eigenvectors is present in the propagated field.** With a prescribed slow circular sweep, the measured relative phase of opposite traversals agreed with twice the predicted Berry phase within 0.000092 rad across 160 tests. A second, shifted elliptical path gave agreement within 0.000110 rad. The comparison uses only the two endpoint readouts and works modulo 2π. A separate single-run measurement needs the dynamical phase.

The external drive matters. The experiment prescribes continuous rotations of the real five-component counter along every spatial link. It establishes a response of the free, driven recurrence, with no claim that the original unforced law generates these rotations or a dynamical gauge field. A loop phase need not be quantized. This is distinct from determining a topological invariant over the entire momentum torus.

## The microscopic experiment

Keep R250's ideal linear deviation equation and the ordered drive d=(1+η,1+1/η,1+1/η,1+η), η=1+.04[.2 ln(84.79318771573914)−.8]. The free update at each tick is

    x_{t+1} = (d_{t mod 4} I − .04 L) x_t − x_{t−1}.

Write k=.20890894205034952/n² and J=1+.20890894205034952−k. The bare spatial links have weights k for a unit jump and J for a jump of five in either direction. The signed counter indices r=±1,±2 use exp(2π i r z/5). An external uniform Peierls angle A=(A_x,A_y,0) multiplies the neighbor field across a directed step s along axis a by exp(i r s A_a). It leaves the neutral component unchanged. Opposite charges receive conjugate factors, preserving reality. In the five real components this means exact trigonometric interpolation of fractional counter shifts, a new control beyond the original integer permutations. The same angle rotates both jump lengths. There is no nonlinear coupling and no force added to maintain a particular instantaneous eigenvector.

Take a periodic 5×5×5 spatial cell and five counter values. Real data Re[u_x exp(2π i r z/5)] independent of y,w stay in this subspace. With X=rA_x and Y=rA_y the full spatial operator restricted to this exact subspace is

    (D u)_x = [4−2 cos(Y+2π r x/5)] u_x − exp(i X)u_{x+1} − exp(−i X)u_{x−1},
    L = k D + J[4−2 cos(5X)−2 cos(5Y)] I.

Both temporal slices evolve at every microscopic tick, allowing interband and opposite-frequency transitions. The reduction omits no modes accessible from this initial subspace. After the initial preparation, evolve.cpp never projects back onto the instantaneous eigenbasis. Independent real-space code cell.cpp instead advances all 625 real variables per slice, including both jump lengths, full counter interpolation and magnetic y shifts. For 16 cases with 128 or 512 blocks the largest discrepancy over every strobe and both slices was 4.54×10⁻¹³ or less. Final complex branch amplitudes agreed within 7.72×10⁻¹⁴. The launch eigenbasis and drive constants are common to these implementations.

In block j of M, set φ=±2πj/M and freeze A=.22(cos φ,sin φ,0) for the next four ticks. The final readout uses the starting angle after closing the loop. The two directions visit the same set of control values. We keep the same temporal branch when reversing charge, which requires a separately prepared second experiment. Complex conjugation of a single real-field trajectory would reverse both charge and temporal sign.

## Prediction and independent readout

For normalized instantaneous eigenvectors v_a of D, order a=0,…,4 by increasing eigenvalue. At fixed parameters each band has a real 2×2 four-tick transfer T with determinant one. Let 2 cos θ=tr T, 0<θ<π. Write ζ=(exp(−iθ)−T₁₁)/T₁₂, so Im ζ>0. The initial two-slice state is R_a=(v_a,ζ_a v_a). At the end, for current and previous fields u,p, compute the return amplitude from the original basis,

    a_out = [⟨v_a,p⟩ − conj(ζ_a)⟨v_a,u⟩]/[ζ_a−conj(ζ_a)].

There is no projection during evolution. The same formula at the endpoint yields all other positive-branch amplitudes. Replacing ζ by its conjugate gives negative-branch amplitudes. The signed action Im⟨u,p⟩ is conserved by every tick since the instantaneous spatial matrix is Hermitian. Each final branch amplitude squared is weighted by Im ζ_b / Im ζ_a using the positive ζ_b. Positive and negative contributions enter the action with opposite signs. Leakage is the sum of the other positive contributions or, separately, the absolute contributions of the negative branches. These are action weights. They need not be probabilities for an arbitrary driven protocol.

With the above orientation convention, the phase prediction is

    γ_a = arg ∏ⱼ ⟨v_a(φ_{j+1}),v_a(φ_j)⟩,
    arg a_out = −Σⱼ θ_a(φ_j) + γ_a + O(1/M).

The product closes with the first eigenvector, which removes its arbitrary phase convention. The correct two-slice transfer is not unitary in the naive Euclidean metric. Nevertheless the extra scalar factor in each instantaneous left-right eigenvector overlap is (ζ_j−conj ζ_{j+1})/(ζ_{j+1}−conj ζ_{j+1}). For the palindromic drive the lower-left transfer entry is minus the upper-right, giving |ζ|=1. With ζ_j=exp(iα_j), 0<α_j<π, this factor has phase (α_j−α_{j+1})/2. The phases telescope around the loop. This explains why the spatial overlap alone predicts the adiabatic geometric phase here.

The raw ratio arg(a_forward conj a_reverse) predicts 2γ modulo 2π because the dynamical phase is exactly the same on the two traversals. It measures γ modulo π. A second ratio compares r and −r with the same orientation. The spatial operators are conjugate and the temporal frequencies agree, so this predicts the same doubled phase. These controls are symmetry-related. The single-run angle after adding Σθ checks the choice of γ modulo 2π.

## What was seen

The circular overlap phases in radians at positive orientation for bands 0 through 4 are approximately

* r=1 gives 0.08622, 0.93895, −1.06676, −0.12219 and 0.16377.
* r=2 gives −0.07806, 0.75816, −0.98877, 2.60400 and −2.29532.

Negative charges reverse them. The closed product is unchanged within 3.3×10⁻¹³ rad under independently changing the arbitrary phase convention at every sample. A 16,384-point loop and its half-resolution version differ by at most 6.75×10⁻⁸ rad on the main panel. For M≤16,384 use the exact parameter grid for Σθ. For longer sweeps multiply the fine-grid average by M. The 8192 versus 16,384 discrepancy after scaling by the largest M was below 2.8×10⁻⁸ rad. This is a convergence diagnostic. The raw ratio checks need no quadrature.

For each resolution n=1,2,4,8 choose M=B n² blocks. All 160 circular measurements per B include both orientations, both signs of each charge magnitude and all five initial bands. At B=128,512,2048,8192,32768 the worst direct errors after dynamical subtraction were 2.442, .9012, .2136, .05381 and .01329 rad. The respective raw reversal ratio errors were 1.503, .4878, .02451, .001302 and .0000911 rad. The two fast sweeps show substantial mode transfer. Worst positive-band leakage dropped from .879 at B=128 to .000104 or less at B=32768, and opposite-branch leakage at that last setting was below 7×10⁻¹². All primary phase targets passed. The largest relative signed-action drift over the 1080 primary and control trials was 1.75×10⁻¹² or less.

For example at r=2, n=1, band 3 the predicted positive loop angle was 2.603996 rad. The direct reading at M=32768 was 2.616274 rad. Opposite traversal gave a raw relative phase of −1.075168 rad, within .000026 of the wrapped doubled prediction.

**Refinement alone makes the experiment worse at fixed block count.** At M=8192 the maximum direct error grew from .0538 to .2136, .8205 and 2.3594 rad at the four resolutions. The smallest sampled chord distances between the chosen Floquet multiplier and any other multiplier fell from .02251 to .005939, .001506 and .000378. Along this circle the scalar fifth-link term is positive and of order one. Differences of distinct spatial eigenvalues in L scale as n⁻². The temporal phase gaps inherit this scaling. Eigenvectors are independent of n, so keeping the control step small relative to the gap costs order n² blocks. At the slowest scaled budget the four maximum direct errors were .01329, .01270, .01258 and .01250. No universal refinement law for paths through vanishing fifth-link energy follows.

A frozen-angle control produced a direct residual below 2.7×10⁻⁹ rad. A second control went out and back on A=.22(cos φ,0,0) with zero geometric phase. Its direct residual reached .04611 rad even at B=32768, whereas the ratio residuals stayed below 2.4×10⁻¹² rad. This discrepancy motivated the finite-speed calculation below.

## Why the opposite-path ratio works better

[The perturbative derivation](derivation.md) predicts a leading angle correction C/M from the instantaneous eigenvector derivatives, all gaps and the signed action. It is even under path reversal. This calculation was developed after seeing the primary measurements and uses no fit. For the slowest circle it reduced the largest direct error from .01329 to .0000458 rad and improved all 160 cases. For the retraced control the largest error fell from .04611 to .000111 rad. The expansion is inaccurate for fast sweeps.

For an independent holdout, we froze an offset ellipse A=(.037+.185 cos φ+.043 sin φ,−.053+.158 sin φ,0). The formula was unchanged. Across 80 runs at B=32768 and n=1,4 the largest direct residual declined from .01594 to .00005991 rad, improving every case. The raw reversal ratio error was .000110 rad or less. Thus the correction also predicted the shift on a path lacking the circular symmetry. A further 120 runs on this ellipse test smaller budgets.

## Replay

Run sh replay.sh in this directory to compile with a C++17 compiler and repeat all tests serially. Only standard Python 3 is required for the analysis. Use sh replay.sh scores for a hash check and scoring of the archived data without simulation. Platform-specific floating-point differences can change hashes after a fresh simulation. See protocol.md for the original design, correction.md for the subsequent coefficient and validation.md for the held-out path. The custom Hermitian Jacobi eigensolver checks residuals in modes.hpp. The same solver supplies initial states and overlap predictions. A preliminary overlapping-eigenvector calculation with the earlier system eigensolver guided the circle radius. Results are numerical tests of the specified driven law, with no gauge-field dynamics inferred.

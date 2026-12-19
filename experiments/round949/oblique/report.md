# R949 · A limiting energy cone for oblique waves

**The scaled 125-layer balanced tour has the same limiting maximum group speed .712768190 in three dimensions as on an axis. Arbitrary finite-energy packets also obey an exponential bound outside that limiting cone.** The argument controls a changing internal polarization, Bloch vector, and band index. For growing separable palindromes it gives a residual speed interval of 1.34 ppm or less. This sharpens the .772733 bound of [R934](../../round934/front/report.md) and extends [R942](../../round942/front/report.md) beyond axial eigenstates.

All upper bounds below are conditional on the scalar frequency inequalities checked numerically in R942. Those checks covered between-node variation analytically and used floating-point arithmetic without certified rounding. The extension from the scalar inequalities is analytical. [Protocol](protocol.md). The energy estimate was developed after the group-velocity calculation.

| Separable profile on each axis | Limiting lower speed | Limiting upper speed C |
|---|---:|---:|
| 125-layer balanced tour, P=125h→0 | .712768190 | .712768190 |
| 502-layer palindrome, P=502h→0 | .713847405 | .713847405 |
| 1002-layer palindrome, P=1002h→0 | .713308262 | .713308262 |
| 251-child Hamiltonian substitution, growing depth, P=2.5 | .712768190 | .712769141 |
| 501-child rotor substitution, growing depth, P=2.5 | .712768190 | .712768429 |

Entries are rounded. The exact expressions are the harmonic series speeds and parent averages in R942. The lower speeds follow already from axial traveling branches. In the balanced case every direction attains the same limiting slope near the origin by the neutral corrector. For the two fixed palindromes the limiting neutral slopes are lower than the displayed maxima.

## Setup and claim

Use unit kinetic energy and positive scalar stiffness b along a link. For axis i and internal label g, b depends only on the longitudinal coordinate j_i and g. The same label is compared on both ends. The internal positive Hessian M is the actual right-hop graph with bounded norm. The microscopic equations are linearized, continuous in time and discrete in space. No new interactions are added. Separability matters, and the transverse ternary cube of R925 remains unresolved.

Use scaled time s=t/h and store site velocities v, oriented edge differences e_i weighted by √b/h, and internal differences f weighted by the graph factors. Write B_i v=√b (v_next−v) and M=Q*Q. In these variables the skew-adjoint generator A has site equation −Σ B_i* e_i − h Q* f and edge equations B_i v, h Qv. The squared norm is twice the physical energy up to the fixed integration measure. Allow arbitrary edge data, including compatible gradients as a special case. Assign each spatial edge its midpoint.

For any unit vector ξ, any ε>0, and all sufficiently small h there are κ>0 and K finite, independent of h and time, such that initial data supported on ξ·x≤0 satisfy

    ‖state(t)‖_{ξ·x≥R} / ‖state(0)‖ ≤ K exp{−κ [R−(C+ε)t]/h}.

The energy fraction uses the square. The constants are existential and may be poor for a practical mesh. For compact launches, finitely many directions approximate a ball with arbitrarily small extra speed slack. At fixed h there are still arbitrarily early tails, as proved by the nonzero shortest-path Taylor term in R934. The estimate concerns energy in refinement. It is neither a strictly causal finite-spacing stencil nor a statement about nonlinear clocks.

## Current on approximate eigenstates

Conjugate by exp(κ ξ·x/h) and call the changed generator Aκ. Its difference from A has norm O(κ) uniformly in h and in cell size, by bounded degree. The Hermitian part is κ Vξ+O(κ²). With components taken along each positive edge,

    ⟨V_i⟩ = − Re Σ conj(e_i) √b (v_next+v),   Vξ = Σ ξ_i V_i.

The sums use the same normalization as the energy norm. Equivalently V_i is the derivative of iA in the dimensionless Bloch phase per step in the midpoint gauge. Its expectation on an eigenstate gives physical group velocity. At degeneracy use the projected derivative on the eigenspace. The claim needed for the energy bound is stronger. For normalized states ψ=(v,e,f), real Ω, and sequences h→0 with

    ‖(A+iΩ)ψ‖→0,

we show limsup |⟨V⟩|≤C. Here the bars mean the Euclidean norm of the three expectations. This includes approximate eigenvectors with no spectral gap. The proof applies on Bloch fibers or the infinite lattice. For the latter use partial Bloch transforms on the transverse coordinates. The frequency stays bounded by the uniform operator norm, so it suffices to take subsequences. Negative frequencies reduce by conjugation.

### Ω approaching zero

In this case each ‖B_i v‖ tends to zero and the total divergence Σ B_i* e_i tends to zero. Individual flux divergences need not vanish, especially for arbitrary static edge data. Partition each line into fixed blocks, one complete tour or one complete depth-m descendant. Put r=1/b and H=1/mean_block r in each block. Form a bounded primitive χ of Hr−1 along i, zero at block endpoints, separately per label. It is constant transversely. The bound on χ may depend on fixed block size.

Test the total divergence against χv. By discrete summation by parts, transverse terms vanish with the velocity gradients, as do longitudinal terms with a difference on v. The remaining identity is

    Σ conj(e_i) √b (Hr−1) v = o(1).

We can replace (v_next+v) by 2v in the current. Thus its weight √b can be replaced by H/√b. On each fixed block v differs in total L² by o(1) from its block mean by the elementary finite-chain Poincaré inequality. Therefore

    ‖H v/√b‖² ≤ max_block H ‖v‖² + o(1).

Apply Cauchy to each axis, sum squares, and use ‖v‖² Σ‖e_i‖²≤1/4 for normalized states. The factor two from the two endpoint velocities cancels the factor one half from the product of the norms. The cap is √max H. For growing words, take h→0 at fixed depth m first. Occupancy differs from uniform by weight L^(−m) on the parent, so taking m→∞ gives .712768190. This handles slow scaled frequencies even when the physical frequency diverges.

### Ω bounded away from zero

The approximate first-order equations imply f=o(1), e_i=i B_i v/Ω+o(1), Σ‖B_i v‖²=Ω²‖v‖²+o(1), and ‖v‖²→1/2. Set u=√2 v. Then

    (Σ B_i*B_i−Ω²)u=o(1),   ‖u‖²→1,
    E_i=‖B_i u‖²/Ω²,   Σ E_i→1,
    |⟨V_i⟩| = |Σ b Im(conj(u) u_next)|/Ω + o(1).

The neglected graph and eigenvector errors are norm bounds independent of dimension. The spatial operators commute separately at every label. Holding the axis i fixed, resolve the transverse operators in a common orthonormal basis. In a channel with transverse eigenvalue τ, longitudinal profile w satisfies

    (B_i* B_i−s²)w=ρ,    s²=Ω²−τ.

The sum of ‖ρ‖² tends to zero by unitarity. The longitudinal current splits in this same basis. Write sums over channels to include spectral integrals.

For s²≤δ²Ω², including evanescent channels, the total longitudinal energy divided by Ω² is ≤δ²+o(1), by taking inner products with w. Their contribution to the current is ≤√max b times δ+o(1) by Cauchy. Likewise s>3 has vanishing norm and energy since ‖B_i*B_i‖≤4 max b=8.41. On the remaining channels s is uniformly positive at fixed δ. There the one-dimensional argument below gives the aggregate inequality

    Σ |Σ_j b Im(conj(w_j) w_{j+1})| / s  ≤  C Σ ‖w‖² + o(1),

and the same inequality with channelwise weights s/Ω. In particular

    |⟨V_i⟩| ≤ C Σ (s/Ω) ‖w‖² + O(δ)+o(1)
              ≤ C √E_i + O(δ)+o(1).

The second line uses Cauchy, total channel mass ≤1+o(1), and replacement of s²‖w‖² by ‖B_i w‖² with total error bounded by ‖u‖ times total residual norm. Send δ to zero and sum **squares** over axes. This gives C rather than √3 C. A changing band, transverse multiplicity or a crossing does not affect the estimates.

### Scalar step for arbitrarily small residuals

On the retained channels put p_j=b_j(w_{j+1}−w_j)/s. On any fixed-length block these obey the R942 recurrence with an additive kick proportional to ρ_j/s. The block state differs from exact transfer with matching initial state by O_block,δ(‖ρ_block‖), by iterating a bounded number of bounded matrices. Its energy and current errors in aggregate tend to zero by Cauchy since the summed norms of w and p stay bounded. The constants need no spectral gap.

The R942 area inequality on a scalar segment of length n is

    Σ_j (|w_j|² + r_j |p_j|²) ≥ 2 √D(s) |J|,   J=Im(conj(w_j) p_j).

The numerical premise from R942 (`../../round942/front/bound.txt`) is √D(s)≥n √mean_block r for the relevant block and cut, uniformly on 0≤s≤3. For fixed words choose the checked cyclic cut per label, repeat that partition, and sum. The scalar energy sum equals twice the mass up to o(1) by the residual equation. This gives the claimed bound with C equal to the fastest harmonic speed.

For growing words **do not assume small total residual accumulated across the entire cell**. First partition into fixed depth-m superblocks. Compare to an exact transfer on each superblock, so J is constant *within that superblock*. Apply the area inequality to its L-child segments. The resulting coefficient of 2|J| per site is the mean of √mean_segment r. Within each depth-m superblock the parents of those segments have uniform occupancy up to weight L^(1−m) on a single label. The coefficient thus tends uniformly to

    mean_parent √[(1−1/L) mean r + r_parent/L] = 1/C.

Take h→0 at fixed m before m→∞. This gives the same bounds as R942 and controls many more states than exact Bloch eigenvectors. Multiplication by the bounded channel weights s/Ω leaves the argument unchanged. The transfer constants can rise rapidly with m, precluding a useful quantitative convergence rate from this proof alone.

## From currents to an exponential energy bound

The approximate-eigenstate conclusion entails a uniform inequality for sufficiently small h,

    ⟨z,Vξ z⟩ ≤ (C+ε/4) ‖z‖² + Kε ‖(A+iΩ)z‖²

for every real Ω, ξ of unit norm and every z. Otherwise a normalized sequence would violate the conclusion since Vξ is uniformly bounded. This argument is insensitive to large degeneracies of the zero eigenspace.

Apply the inequality to the time Fourier transform of χ(s) exp(sA) z with a smooth cutoff on [0,T]. Plancherel turns the residual integral into ‖χ′‖² ‖z‖². Take χ equal to one except for fixed-width ramps at the ends. Both the derivative cost and the omitted velocity integrals on the ramps are bounded independently of T. Thus for a fixed sufficiently large T the unweighted flow has time-averaged expectation at most (C+ε/2) ‖z‖². This step avoids an assumption about uniform eigenvalue separation.

For fixed T the weighted and unweighted flows differ in norm by O_T(κ) by Duhamel, uniformly in h. Differentiating the weighted squared norm and integrating to T yields at most

    [1 + 2κ T(C+ε/2) + O_T(κ²)] ‖z‖².

Choose κ small enough to bound the norm amplification by exp(κ T(C+ε)). Iterate complete intervals and use the elementary Hermitian-part bound on the last interval. Restoring physical coordinates gives the announced inequality. For infinite-volume data first take finite support. The banded exponential series justifies conjugation there, then density extends the result for initial half-space support. This argument includes static curl variables and requires neither a finite-dimensional Schur estimate nor a bound on Bloch eigenvector condition numbers.

A smaller uniform speed would conflict with packet transport in a regular traveling branch. For each fixed mesh use a packet narrow in Bloch vector on a smooth sector with projected slope exceeding the proposed bound, and truncate in space in norm. At long times the transported packet retains a positive norm beyond the proposed speed by stationary phase or the Fourier position operator. Truncation errors stay bounded by unitarity. For the balanced tour a direct lower test uses the simple neutral branch arbitrarily close to zero. The axial invariant subspace for fixed palindromes can alternatively be tested with transverse packets increasingly broad for each fixed propagation time. The projected neutral spatial corrector separates by axes since M is spatially constant and the axial source is independent of the transverse coordinates. All directions have identical axial coefficients and zero cross terms. In the balanced refinement limit its speed is therefore the same c.

## Numerical checks

The independent scaled-space check sets h²M to zero before diagonalization. This is exact for the limiting spatial operator and does not simulate a finite-h coupled cube. For a product eigenvector, if λ_i and d_i are the one-dimensional squared frequencies and group slopes, the squared total speed is Σ λ_i d_i² / Σ λ_i. The 125 tour columns reduce to 25 cyclic classes. At each selected phase triple [check.py](check.py) computes all 125³ products per class, representing 244,140,625 bands counting labels. A second maximization uses the zero of Σ_i max_j λ_ij(d_ij²−q). The two methods agree to 1.2×10⁻¹⁶. These checks on product states complement the proof for arbitrary superpositions.

| Phase across the cell | Largest norm | Winning zero-based indices | Largest norm with every index ≥5 |
|---|---:|---|---:|
| (.10,.20,.30) | .712757 | 0,0,0 | .595556 |
| (1.21,1.73,2.19) | .712013 | 0,0,0 | .660887 |
| (2.95,3.05,3.11) | .657956 | 1,1,0 | .451986 |

Full results (`check.txt`). Near the zone corner a folded pair of higher modes wins, so following only the lowest product would miss the fastest state there.

[exponential.py](exponential.py) checks the scalar tilted generator numerically. At zero real phase and equal tilt κ along each axis the identical-factor product mode has growth divided by total tilt √3κ equal to the single-axis ratio. Its maximum over labels (`exponential.txt`) drops from .713405 at κ=.01 to .712768644 at .00025. This confirms why the energy statement allows arbitrary positive speed slack and chooses the tilt accordingly. The calculation does not measure transient amplification or prove a finite-κ optimum.

Run `sh replay.sh` with the local R408 Python environment. Rechecking the scalar input inequalities uses the separate R942 replay.

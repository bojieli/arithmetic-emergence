# Sharp window order for uniform observation of the free rule

Consider real-valued free solutions on periodic spatial grids with lengths divisible by five and all five counter values. Let P be orthogonal projection onto any three labels, at every position. Over T consecutive slices put

    E = Σ ‖qₜ‖²,    Evis = Σ ‖Pqₜ‖²,    σ = inf √(Evis/E),

with the infimum over solutions with nonzero E. All norms are Euclidean. This ratio asks how much of the trajectory can remain hidden in the worst case. It is distinct from a recovered initial velocity norm or the energy of the model.

For every integer d≥1, T≥510000000 d² guarantees σ≥1/13062 on all these grids. The numerical constant is deliberately conservative. Conversely, along a sequence of grids and any T=o(d²), σ tends to zero. Thus a uniform positive lower bound across all modes requires order d² ticks, and that order suffices. The argument concerns the free rule with the magnetic translations of R250. The long-wave restriction at the end is a different statement.

## 1. Three spatial powers

Write B=(X+X*+Y+Y*)/4 for normalized nearest transverse adjacency. The translations X,Y are permutations with the Y move shifting z by X coordinate. B is self-adjoint and has norm at most one. For every spatial vector q,

    ‖q‖ ≤ 25 ‖Pq‖ + 36 ‖PBq‖ + 16 ‖PB²q‖.

At X nonzero modulo five, Y traverses a five-cycle on labels. For either missing label one can choose a visible Y neighbor whose other Y neighbor is visible. The chosen rows are distinct, because each contains exactly one missing input. Solving those rows gives the norm bound 4‖PBq‖+4‖Pq‖ on missing sites at nonzero X residue. Call all entries except missing sites at X=0 residue the known set. Its norm is bounded by 5‖Pq‖+4‖PBq‖. The same first estimate applied to Bq bounds its missing entries at X=1 by 4‖PB²q‖+4‖PBq‖. At each missing site in X=0 residue, choose the row of B one X step ahead. Its remaining neighbors are in the known set. Solving gives 4 times the last Bq bound plus 4 times the known-set bound. Combining these estimates gives the displayed inequality. By Cauchy-Schwarz,

    Σⱼ₌₀² ‖PBʲq‖² ≥ δ ‖q‖²,     δ=1/2177.

## 2. Temporal recurrence and endpoint control

The free equation is qₜ₊₁+qₜ₋₁=(Sₜ+αB)qₜ with α=.16 K₀/d². The remaining operator Sₜ comprises scalar terms, W neighbors and fifth links. It is self-adjoint and commutes with B and P. Fifth links preserve the counter and commute with all spatial moves. The free positive Laplacian has spectrum in [0,12(1+K₀)] by the norm bound on each shift.

For a spatial eigenvalue L the four factors have scalar recurrence coefficients A,D,D,A, where A=1+u−.04L, D=1+v−.04L. The values u and v are .968+.008 log r for r=84.79318771573914 and 35.209983648649875 respectively. The four-step transfer has determinant one and trace

    (AD−2)²−2−(A−D)².

At L=0 its trace is at most two since uv≤1 and AD−2=u+v+uv−1≤u+v. The trace decreases as L increases throughout this interval, with AD−2≥.0156205>|A−D| at the other end. Thus the trace stays in [−2,2]. bound.py checks these inequalities with rational bounds on logarithms, including the variant v=1/u. No diagonalizability at a repeated temporal root is needed.

At each temporal residue the scalar sequence satisfies a second-order recurrence with that trace. If τ is half the trace, the Chebyshev doubling identity gives

    qᵢ = 2 Tⱼ(τ) qᵢ₊₄ⱼ − qᵢ₊₈ⱼ.

It holds componentwise in the orthonormal spatial eigenbasis, with |Tⱼ(τ)|≤1, and also backward. For i=0 or 1 sum the squared norm estimate over j=1 through floor((T−2)/8). Each slice occurs at most twice and the two squared coefficients add to at most five. There are at least T/16 such j for T≥32. Consequently each of the first two and last two slice norms squared is at most 160 E/T.

## 3. Discrete Wronskian

Put I={1,…,T−2}. For uₜ=Bⁱqₜ and vₜ=Bʲqₜ, the two sequences obey the same temporal recurrence. Self-adjointness of Sₜ and commutation with P cancel its contribution when subtracting,

    α [⟨PBuₜ,vₜ⟩−⟨Puₜ,Bvₜ⟩]
       = Wₜ − Wₜ₋₁,
    Wₜ = ⟨Puₜ₊₁,vₜ⟩−⟨Puₜ,vₜ₊₁⟩.

After summation, moving one B factor across P costs at most 640 E/(αT) in absolute error, by the four endpoint bounds. For j=0,1,2 move all j powers from the first side of ⟨PBʲq,Bʲq⟩ to the second. The three resulting sums are each bounded by √(Evis E) since B is a contraction. The spatial inequality then yields

    δ(1−320/T) ≤ 3 √(Evis/E) + 1920/(αT).

At the stated T the first left factor in parentheses is at least 3/4 and the boundary error is at most δ/4. This proves the uniform lower bound.

## 4. Necessity for unrestricted data

Take period ten in W with momentum π/5 and phase one in Y and across an X cell. The remaining free spatial operator is a fixed 25-dimensional block. Use q₀ a unit vector in an omitted label at X=0 residue and q₋₁=0. Here Pq₀=PBq₀=0. Complex Fourier data may equivalently be replaced by a real cosine in W.

At κ=.04 K₀/d² the transfer is a scalar temporal recurrence with L∞=4(1+K₀), perturbed in its upper-left block by κ[4B−(2−2cos(π/5))I]. The scalar four-step trace lies strictly between −2 and 2, so products over any time interval and their inverses are bounded by a fixed M. Expand the ordered product by choosing the perturbed factor at j time indices. Each term has norm at most M^(j+1)(8κ)^j. The scalar product and all first-order terms are killed by P. Hence the projected state at every time through T is bounded by

    M (8MκT)² exp(8MκT)/2.

For κT→0 the full two-slice state differs from the scalar one by o(1), so its norm stays above 1/(2M). Summing overlapping pairs gives E bounded below by a fixed multiple of T for T≥2. Thus σ≤O((κT)²). This also covers increasing grid sizes by repeating the same block. The witness can be scaled to arbitrary small amplitude.

## 5. A bounded smooth sector with an exact neutral zero mode

For v=1/u the positive free factor e=(1,u,u,1) is exactly periodic. Consider fixed compact Bloch families with d²L a bounded matrix, where L is now the spatial Laplacian on the block. This includes fixed physical wave numbers approaching an ordinary zero or a fifth-link alias. Write qₜ=eₜψₜ and Jₜ=d eₜ eₜ₊₁(ψₜ₊₁−ψₜ). Then

    Jₜ−Jₜ₋₁ = −(.04/d) eₜ² (d²L) ψₜ.

Taking four steps gives the identity plus 4/d times the averaged first-order generator, with a uniform O(d⁻²) remainder on the compact family. In time t/d the limiting equations have ψ′=⟨1/(eₜ eₜ₊₁)⟩J and J′=−.04⟨eₜ²⟩L*ψ, along any convergent subsequence d²L→L*. Multiplying the bounded four-step products proves convergence on fixed intervals. The discrete time norms after division by d converge to their integrals weighted by ⟨eₜ²⟩.

Every such L* is a scalar minus 4K₀B* because fifth moves and W are scalar on a block. The limit of the spatial inequality still holds for B*. If Pψ vanishes over an interval, two and four derivatives imply PB*ψ=PB*²ψ=0, hence ψ=0 and J=0. Normalize the initial pair (ψ₀,J₋₁) to unit norm. Compactness now excludes a sequence of vanishing visible fractions at any fixed positive interval length. Thus order d ticks suffice in this sector for the exact-zero-mode model. The constant depends on the compact family and duration.

With the displayed decimal logarithm arguments treated as exact reals, uv differs from one by about −1.82×10⁻¹⁷. Even the L=0 scalar block is then weakly elliptic. The exact zero-mode argument is not a literal infinite-d theorem for those rounded inputs. The unrestricted upper and lower window results above hold in both conventions.

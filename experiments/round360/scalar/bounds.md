## Microscopic law and bounds

Write K=K₀/d² and H=1+K₀−K. In point.cpp the linear step is aₜqₜ−qₜ₋₁−.04Lqₜ where 1.996≤aₜ≤2.004 and L has link weights K at unit displacement and H at displacement five along each axis. The nonlinear term projects the mean over labels, smooths it by the convex filter in the code, and uses b=s/√(1+s²) at filtered value s. The coupling is γ=.032. For fixed physical trajectories, label-independent contributions can be ignored when computing within-site differences. Future permutations and common linear coefficients preserve that subspace. The coefficients themselves must still use the actual nonlinear trajectory.

The maximum absolute state M and maximum absolute label mean S are bounded at ticks 0 through 3 by

    M ≤ (.1,.11,.33,.79),    S ≤ (.02,.022,.066,.17).

To see this, every filtered mean is bounded by M. The mean and charged link differences are bounded by 2M and 4M. The sums of linear and charged interaction weights are bounded by 6·1.209 and 6·.209. The nonlinear correction including stabilization is at most B(M)=.04[.032(36·1.209+96·.209)M²+M⁵]. The linear matrix on the current slice has nonnegative entries and row sum aₜ, also for the mean. For X=M or S use X₁≤1.004 X₀+B(M₀) because the first two slices coincide, then Xₜ₊₁≤2.004 Xₜ+Xₜ₋₁+B(Mₜ). single.py checks the inequalities with rational numbers.

It follows that |γ(bᵢ+bⱼ)|≤.011 on every link. In units ρ a unit transverse hop has coefficient 1−.8γ(bᵢ+bⱼ), between a=.9912 and 1.0088. A displacement of four has coefficient −.2γ(bᵢ+bⱼ) bounded in absolute value by e=.0022. It is important that this second shift reaches a different site on the full lattice. Together the realizations of one transverse direction modulo five have absolute weight at most u=1.011 times ρ. A displacement of five preserves the transverse residue and label. Longitudinal W shifts never change labels.

## Counting the four-step paths

We can set f(0)=0 by a per-row label translation, and choose initial label zero. Let a₁=f(1), b₁=f(−1) and d₂=f(2). At the positive detector, two step paths have labels 0 and a₁. Four transverse walks counted on residues have the label multiset

    10(e₀+eₐ₁) + e₋ₐ₁ + e₂ₐ₁ + e_b₁ + e_d₂,

where eⱼ denotes one occurrence of label j. The integer calculation in theorem.py checks this on all 625 normalized rules. Four nearest transverse hops reaching the residue of either detector also reach the true site because N≥10. For each of the 24 walks this realization contributes at least a⁴ρ⁴. The total magnitude of realizations containing a displacement of four, whether or not they reach the right site, is at most 4eu³ρ⁴, by marking one such hop. The signed total per walk is therefore positive and between .95616ρ⁴ and 1.04474ρ⁴ after normalization by A.

For clarity, if Bₜ denotes the current-slice operator on the actual trajectory with the equal predecessor absorbed into B₀ and common label contributions omitted, tick four has ordered operator

    B₃B₂B₁B₀ − B₃B₂ − B₃B₀ − B₁B₀ + I.

Only two or four hops changing a transverse residue can reach the detector. The dominant two-hop terms require special treatment because the remaining motions can leave the launch plane.

## Bounding the dominant contribution without a grating

Let p=(.996,1.996,1.996,1.996) and q=(1.004,2.004,2.004,2.004). At each tick i, subtracting the diagonal part of all link terms leaves an on-site coefficient between pᵢ−.291 and qᵢ−.289. The absolute sum of off-diagonal shifts preserving the transverse residue is bounded by .291. For this non-transverse part including its diagonal, the absolute row sum is at most qᵢ+.0001. These follow from the total linear diagonal subtraction .04·6(1+K₀), its maximum nonlinear change 6ρ·.011 and the absolute weight of negative W links. The exact rational comparisons appear in bound.py.

For each shortest transverse route, choose the two non-transverse slots i<j. If both residue-changing moves are nearest hops, exactly one of the remaining slots cannot move off site because it would leave a nonzero W displacement or a transverse displacement of five. Both remaining slots must be diagonal or both must move. The second possibility contributes in absolute value at most u²·.291² in units ρ². Marking a non-nearest transverse shift costs in total

    D = Σᵢ<ⱼ 2eu(qᵢ+.0001)(qⱼ+.0001).

For the three two-factor subtractions, only two nearest transverse hops reach the detector. Thus the coefficient of each shortest route in units Aρ², apart from the common background, lies between

    Σᵢ<ⱼ [a²(pᵢ−.291)(pⱼ−.291) − u²·.291²] − 3u² − D
    Σᵢ<ⱼ u²[(qᵢ−.289)(qⱼ−.289)+.291²] − 3a² + D.

These limits are approximately 8.44500 and 10.43127. Allowing for all 24 four-hop paths and measurement errors gives a total range between 8.44324 and 10.43302 in units |g A|ρ² when the shortest labels are distinct. The largest gap separates those two dominant labels from the other three. If the shortest labels coincide, a single dominant label remains and the split fails.


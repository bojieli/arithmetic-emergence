# Two local receivers and one point impulse

A repeated source grating is unnecessary for this particular test. Excite one counter label at one lattice site. Four ticks later, the two five-component readings at (1,1,0) and (−1,1,0) determine whether the square increment is constant and nonzero modulo five. This statement holds for the nonlinear update below on a periodic cubic lattice of side N≥10 divisible by five. For N=65 no periodic image can influence the two readings.

## The observation

Let f be any function from residues mod five to residues mod five. A positive x step keeps the counter unchanged and a positive y step at x adds f(x). A square changes the counter by f(x+1)−f(x). The target family consists of f(x)=ax+b with a≠0 modulo five.

The two initial slices are identical, each a single component A at the origin with 0<|A|≤.1. At each detector independently allow a nonzero signed gain g, a common additive offset, an arbitrary permutation of its five labels, and errors of absolute magnitude at most .025|gA|ρ⁴ per component. Here ρ=.04K₀/d², K₀=.20890894205034952, d≥1. Only the link scale and the tick count must be calibrated for the decision rule. The location and single-label preparation are controlled.

At tick four sort each reading. If the largest gap leaves two below and three above, negate and sort again. If the original gap did not divide two from three in either direction, reject. With z₀≤⋯≤z₄ after orientation, reject zero range and compute

    R = (z₁−z₀) / [ρ²(z₄−z₀)].

Accept precisely when R>.15 at both sites. Every target has R≥.17850 at each. Every alternative either gives a different split or has R≤.12966 somewhere. This is a test of the affine family under specified dynamics. It does not identify the generator or derive physical laws from a general unlabeled point cloud.

## Microscopic law and bounds

Write K=K₀/d² and H=1+K₀−K. In impulse.cpp the linear step is aₜqₜ−qₜ₋₁−.04Lqₜ where 1.996≤aₜ≤2.004 and L has link weights K at unit displacement and H at displacement five along each axis. The nonlinear term projects the mean over labels, smooths it by the convex filter in the code, and uses b=s/√(1+s²) at filtered value s. The coupling is γ=.032. For fixed physical trajectories, label-independent contributions can be ignored when computing within-site differences. Future permutations and common linear coefficients preserve that subspace. The coefficients themselves must still use the actual nonlinear trajectory.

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

For the other three labels the available counts sum to at most four. If two distinct labels each get two paths the lowest possible gap from the empty label is [2(a⁴−4eu³)−.05]ρ⁴ in normalized units. Otherwise at least two labels get at most one path each, so the lower gap is at most [u⁴+.05]ρ⁴. Dividing by the range bounds gives the stated separation. For nonzero a₁ the two guaranteed singletons −a₁ and 2a₁ are distinct and outside {0,a₁}. The required counts therefore mean {b₁,d₂}={−a₁,2a₁}. The negative site likewise forces {a₁,f(−2)}={−b₁,2b₁}. If b₁=2a₁, neither −2a₁ nor 4a₁ equals a₁ modulo five. Hence b₁=−a₁ and f(±2)=±2a₁. This is exactly the target rule after undoing the initial translation.

## Direct verification

The literal CPU implementation keeps all spatial shifts and all labels. On side 10 it tested 625 normalized rules, three refinements and five preparations, totaling 9375 trials. Side 65 used 12 selected rules including all four normalized targets at the same settings, adding 180 trials. The preparations were a matched linear control and nonlinear launches ±.001 and ±.1. Each update has maximum coordinate dependency 15, including the two filters and the force links, so the four-tick domain has radius at most 60. The nearest periodic copy is at least 64 steps from either detector on side 65. The smaller side is permitted by the counting bound but can contain image contributions.

All 9555 raw and all 9555 synthetically perturbed readings classified correctly. The perturbations include signed gain, offsets, label permutations and bounded errors. They reuse the simulated data. The near-zero differences challenge finite machine precision, especially after adding a large offset. In units |gA| the guaranteed tolerance falls from 1.219×10⁻¹⁰ at d=1 to 1.109×10⁻²² at d=32. Four ticks also span progressively less physical time as d increases.

Run sh replay.sh for the exact path identities, rational inequalities and archived scores. FULL=1 sh replay.sh also rebuilds and reruns impulse.cpp using a C++17 compiler in a temporary directory.

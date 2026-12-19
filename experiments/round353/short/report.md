# A single reading at two sites tests the counter rule

**Result.** In this particular nonlinear five-state update, one simultaneous reading at two sites four ticks after a controlled launch determines whether every transverse unit square has the same nonzero counter increment modulo five. The two sets of five readings may be independently permuted, shifted by a common additive offset at each site, and scaled by an unknown signed gain at each site. The proof gives an explicit error tolerance. Its rapid decrease under refinement is a serious limitation.

## What must already be known

A step in x leaves the counter alone. A positive step in y adds f(x) modulo five, with f periodic of period five, and a reverse step subtracts it. Going round the square changes the counter by f(x+1)−f(x). A constant nonzero change means f(x)=ax+b with a nonzero. There are 20 such functions among 3125. The test decides membership in this family. It does not identify a unique generator, infer the number of labels, or derive the nonlinear update.

The initial displacement and predecessor are identical. On the repeated transverse grating x=y=0 modulo five, excite a single label with real amplitude A F(W), where 0<|A|≤0.1, |F|≤1 and F(0)=1. Set all other components to zero. The longitudinal profile can vary arbitrarily within that bound. The two receivers are at x=±1, y=1, W=0. They must know the launch time, tick count, and the transverse coefficient

    ρ = 0.04 K₀/d²,   K₀=0.20890894205034952,   d≥1.

The result assumes the stated evolution law. In particular it uses its positive transverse link weights, bounded nonlinear terms, and the period-five transverse preparation. It does not generalize automatically to compact transverse sources or unknown microscopic rules.

## Reading the result

At each site sort the five real readings. Find the largest gap between neighbors. If it separates three lower and two upper values, keep that order. If it separates two lower and three upper values, negate every value and sort again. Reject all other splits. Write the final ordered readings as z₀≤z₁≤z₂≤z₃≤z₄. Reject a zero range. Compute

    R = (z₁−z₀) / [ρ²(z₄−z₀)].

Accept precisely when R>0.115 at **both** sites. With gain g at a site, if the absolute error in each of its five readings is at most

    0.025 |g A| ρ⁴,

every target has R≥0.11943 on both sites. Every non-target either has a different split or gives R≤0.11288 on at least one. The tolerated normalized error is only 1.219×10⁻¹⁰ at d=1 and 1.109×10⁻²² at d=32. These are sufficient worst-case tolerances. Floating point simulation can preserve much smaller differences when the common background is tiny.

## Why the algebra appears

Translate labels so that f(0)=0 and the initial counter is zero. This relabels each y row by a common shift and does not affect sorted readings. Write a=f(1), b=f(−1), d₂=f(2). The two shortest paths to the positive site pass through counter labels 0 and a. If a=0 they coincide. Otherwise these two labels dominate. Consider the other three labels.

For the transverse adjacency operator J, write eⱼ for a unit counter vector at the receiver. The path counts there are

    J² → e₀+eₐ,
    J³ → 0,
    J⁴ → 10(e₀+eₐ)+e₋ₐ+e₂ₐ+e_b+e_d₂.

The arrows denote the five components at the receiver after acting on the source impulse. These identities follow by counting horizontal and vertical steps. theorem.py verifies them for all 625 functions normalized by f(0)=0. The physical update assigns unequal weights to paths. The bounds below show the detector still distinguishes a count of one from a count of two.

For the three less populated labels, the four displayed singletons give nonnegative counts whose sum is at most four. The second-lowest signal can lie above the threshold only when at least two of these labels each receive two paths, so the counts must be {0,2,2}. Because −a and 2a are different and neither is 0 or a, this forces {b,d₂}={−a,2a}. At the other site the same test gives {a,f(−2)}={−b,2b}. Taking b=2a would require a=−2a or a=4a modulo five, both impossible. Thus b=−a, f(2)=2a, f(−2)=−2a. Conversely every nonzero affine slope has these counts. This is the exact algebraic step.

## Why finite nonlinear amplitudes preserve the counts

Write K=K₀/d², H=1+K₀−K and γ=.032. The update in micro.cpp uses a linear gain aₜ in [1.996,2.004], a positive Laplacian with weights K at unit displacement and H at displacement five, and a bounded nonlinear correction. Define the mean over counter labels, smooth it with the specified convex spatial filter, then apply s↦s/√(1+s²). Denote this last value by bₜ at each site.

Along the actual trajectory, every contribution identical on the five labels can be dropped when comparing label differences. Future label permutations and common linear coefficients preserve that subspace. The coefficients themselves are always evaluated on the full physical trajectory. On the transverse period-five grating a displacement of four coincides with minus one, including its effect on the counter. A displacement of five is identity. The remaining effective transverse hop from i to j therefore has coefficient

    ρ [1−γ(bₜ(i)+bₜ(j))].

This expression is exact for the label-dependent part. The W shifts do not change labels. The neutral source and the label-independent subtraction in the nonlinear force cannot themselves change a within-site gap.

### State bounds

Let Mₜ bound the absolute value of every component and Sₜ the absolute value of the mean. For the linear step the row entries are nonnegative and sum to aₜ. At the first step equal slices replace this sum by a₀−1. The nonlinear update contributes at most

    B(M)=.04 [.032 (36·1.209+96·.209) M² + M⁵].

Indeed the filter is convex. The neutral force uses mean differences ≤2M, charged differences after subtracting the mean ≤4M, and summed weights ≤6·1.209 and ≤6·.209 respectively. Its quadratic terms cost at most (6·6·1.209+8·6·.209)M² before multiplying by γ. The charged correction costs another 8·6·.209 M². The stabilizer costs at most M⁵. These deliberately loose bounds apply also to the mean.

For X=M or S use X₁≤1.004 X₀+B(M₀), then Xₜ₊₁≤2.004 Xₜ+Xₜ₋₁+B(Mₜ). Starting with M₀≤.1 and S₀≤.02, rational bounds for ticks 0 through 3 are

    M ≤ (.1,.11,.33,.79),   S ≤ (.02,.022,.066,.17).

Consequently |γ(bᵢ+bⱼ)|≤.064·.17<.011. Set l=.989 and u=1.011. Every transverse step weighs between lρ and uρ. Every path consisting of four such hops weighs between 0.95672ρ⁴ and 1.04474ρ⁴, with positive sign.

### The two dominant labels

Let Bₜ denote the current-slice matrix after omitting label-independent additions, incorporating the equal predecessor into B₀. At tick four the ordered operator is

    B₃B₂B₁B₀ − B₃B₂ − B₃B₀ − B₁B₀ + I.

To reach either receiver a path must take two or four transverse hops. In a four-factor product with two transverse hops choose the two remaining positions i<j. Their action is on-site or along W. Let p=(.996,1.996,1.996,1.996) and q=(1.004,2.004,2.004,2.004). At step i the diagonal coefficient is at least pᵢ−.132 and at most qᵢ. The absolute W off-diagonal sum is at most .097. The absolute row sum of the non-transverse part is at most qᵢ+.0001. These follow by bounding the diagonal subtraction by .04(6·.209+2+6·.209·.011), the W sum by .08(1.209+.209·.011), and the negative W links at displacement four by twice their total magnitude ≤.8·.04·.209·.011. The small negative links are included in the estimate.

Both on-site factors give a contribution from F(0)=1 of known sign. Bound all terms moving in W by their absolute values, using |F|≤1. Thus each shortest label path, in units Aρ² and modulo a common label background, has coefficient between

    Σᵢ<ⱼ [l²(pᵢ−.132)(pⱼ−.132) − u²·.097(qᵢ+qⱼ+.097)] − 3u² > 9.7
    Σᵢ<ⱼ u²(qᵢ+.0001)(qⱼ+.0001) − 3l² < 15.6.

The three subtractions account for the two-factor terms. These estimates do not depend on which transverse route is taken. single.py checks all numerical inequalities with rational arithmetic using the stated coefficient bounds.

### Robust gap separation

Allow the error stated above and divide by |g A| for analysis only. All 24 four-step walks together perturb the scale of a dominant label by at most 24u⁴ρ⁴. Since ρ≤.04·.209, the two distinct dominant entries have a larger gap from the other three than the gap between themselves. If they coincide there is one dominant entry instead and the test rejects. Sorting after sign correction is therefore justified.

The full range in units ρ² lies between 9.6982 and 15.6018 when the dominant labels differ. On target the smaller of the two occupied low-label counts contributes at least 2l⁴ρ⁴ above the empty label. Off target at some site the second-lowest count is at most one, and its separation from the smallest is at most u⁴ρ⁴. Perturbing a gap costs at most .05ρ⁴. These inequalities give the stated separation around .115.

## Numerical checks and limitations

We first used a two-tick normalization. The tick-2 spacing measures the two-hop strength, but a factor-of-two gain change before tick 4 makes the linear rule 01001 pass that earlier criterion. The single-reading test is an analytical follow-up. Its inequalities were derived after the initial simulations and before a separate full-stencil check.

Across 625 normalized rules, six refinements d=1,2,4,8,16,32 and eight preparations there were 30,000 double-precision trials. These comprise the linear compact carrier-8 profile, a deterministic irregular linear control, and nonlinear signed amplitudes .001, .01 and .1. The single-reading test classified all correctly. A second implementation unfolded the original transverse stencils and propagated 7,500 trials, including a new irregular nonlinear profile. The common records differed by at most 2.12×10⁻²² in normalized tick-4 components. The new test passed before and after synthetic permutations, signed gains, offsets and bounded perturbations. The second implementation shares the update formula and initialization code with the first.

In single precision, at d=16 and +.1 there were 12 false positives. At d=32 and +.01 there were 124 false positives, and at either sign of .1 all four targets failed. Accuracy is controlled by absolute error in small label differences. In the earlier two-tick check even an exactly common additive offset rounded to single precision lost the target at d=1. The theorem is a short-time test with a specified preparation and calibrated coupling. It does not show that a generic embedded observer can measure these tiny signals.

Run sh replay.sh for the exact integer checks, rational inequalities and scoring of the saved numerical trials. FULL=1 sh replay.sh also recompiles and reruns the CPU simulations using a C++17 compiler in a temporary directory. Floating point failure counts can vary with the compiler and processor.

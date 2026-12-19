# Can the same observer infer the rule without knowing the link strength?

Yes for three specified local five-component readings, with a precision cost. With only the original pair there is a counterexample at the same error budget. This establishes the minimum number of extra readings when retaining that pair and those times. Other detector geometries, known gain ratios or lower noise may give different answers.

## Assumptions and decision

At a point in a periodic cubic lattice excite one of five counter labels by A on two identical initial slices, 0<|A|≤.1. The side N≥10 is divisible by five. A positive x step preserves the label and a positive y step adds f(x) modulo five. Constant nonzero square increment means f(x)=ax+b with a≠0. Setting f(0)=0 and translating the launch label to zero loses no generality because individual label permutations are unobserved. The nonlinear step, bounds and two-receiver path counts are in bounds.md and point.cpp. A sign reversal of all path labels from the pullback convention leaves the test invariant.

At tick four measure (1,1,0), (−1,1,0), and (2,1,0). A reading may undergo any permutation, independent nonzero signed gain g and common offset. The error allowed on each component is .025 |gA| ρ⁴, where ρ=.04 K₀/d², K₀=.20890894205034952 and d≥1. The decoder never uses d or ρ.

At each of the first two sites sort, find the largest adjacent gap and require a split three below and two above, reversing signs and sorting again if the split is two below and three above. With ordered readings z₀,…,z₄ require both

    z₁−z₀ > .75(z₂−z₀),     z₄−z₃ < .2(z₂−z₀).

At the third site require the largest adjacent gap to exceed .75 of the range. Accept only if all conditions hold.

## Why two readings fail

In the linear limit at either first site the sorted vectors in units Aρ⁴ for positive A are

    01234     [0,2,2,D,D]
    01001     [0,1,1,D+1,D+1].

Write λ=.04(1+K₀)−ρ and pᵢ=aᵢ−6(λ+ρ)−1{i=0} using point.cpp temporal gains. Then D=[∑ᵢ<ⱼ pᵢpⱼ−3+36λ²]/ρ²+22. For either shortest ordering, two cancelling long moves have six slot choices and six directions. On N=10 opposite long moves coincide, doubling 36 to 72. Twelve paths with a cancelling unit W pair and ten transverse paths add 22. An initial analytic check missed the doubling on N=10 and was corrected before rescoring. This correction affects only the linear diagnostic.

On N=65 continuity gives D(d*)=2[D(1)+1] with d*≈1.189005726, an exact collision under independent gains if continuous links are admitted. With integer d=19 for 01234 versus 16 for 01001, matching minima and maxima by offsets and gains at both receivers leaves discrepancy .011453 or less in target units. This is below .025 even if all errors are assigned to the target. Direct nonlinear trials at positive amplitudes 10⁻⁷,.001,.1 also met this tolerance. Linear strict inequality and continuity alone already imply an ambiguity at sufficiently small nonzero amplitude. The nonlinear integer example does not require exact equality.

## Why the first two tests narrow the ambiguity

The path estimates in bounds.md ensure a unique dominant split when both f(±1) are nonzero. Otherwise one receiver has only one dominant label and rejects. Freeze the actual nonlinear coefficients after computing the trajectory. Components constant across labels drop out. The remaining paths carry shifted copies of e₀−1/5. Neutral means through tick three are symmetric under x and y reflections and interchange when both incident increments are nonzero. To prove this, induct on the tick. Mean updates use only earlier scalar fields and squared charged differences on edges. A charged inner product compares two paths of at most two steps each with at most one joining edge. Its value depends on equality of final labels. Projecting the resulting closed walk modulo five and dropping W and displacement-five steps gives length at most five. Such walks reduce to retracings, straight five-cycles, or incident squares. The first two have zero increment and the last have nonzero increment on every rotated or reflected copy. Thus the inner products, scalar updates and subsequent scalar path weights preserve the symmetries. hidden.py enumerates the closed words.

At either site use the local positive x direction pointing toward that site. Set a=f(1), b=f(−1), c=f(2) in these coordinates. Mirroring a path by swapping x and y preserves its weight. Under the auxiliary affine rule ax, the two label increments sum to a by the discrete product rule for xy. Of the 24 transverse words, remove the two sampling b,c and their two swapped partners. In signed step notation these are −x,y,x,x and x,x,y,−x and their swaps. The remaining 20 words and the shortest contributions only involve 0 and a. Their aggregate weights coincide for those two labels by the swap argument. This reasoning keeps the actual nonlinear coefficients fixed. It does not identify the trajectories under two rules.

Restore four contributions with labels −a,2a,b,c and individual weights between l=.95616 and u=1.04474 in units Aρ⁴. Outside the two dominant labels, the sorted counts can be 011,012,013,022,111 or 112. Measurement errors change ordered gaps by at most .05. For 022 the lower-gap ratio is at least (2l−.05)/(2u+.05) and the upper gap at most .05. Cases 012 and 013 give lower-gap ratio at most (u+.05)/(2l−.05), and 112 at most (u−l+.05)/(2l−u−.05). All three fail. For 111 one extra term lands on a dominant label, giving upper gap ≥l−.05 and lower spread ≤u−l+.05. It also fails.

Thus only 011 and 022 can remain. The latter at both sites forces the affine rule because {b,c}={−a,2a} and {a,f(−2)}={−b,2b}. The former at either site requires b=a and therefore 011 at both sites. Then c belongs to {0,a}. Enumeration gives four target and sixteen potential alternative normalized functions.

## Why the extra detector suffices

To reach (2,1,0) by three transverse steps requires x,x,y in some order with labels 0,a,c. Each path has one remaining slot. With all three nearest hops that slot must be diagonal. Marking a possible displacement-four defect costs at most 3·.0022·1.011²·(7.016+.0004) in units Aρ³. Using the diagonal bounds in bounds.md and summing over the four slots places each weight in [5.62036,6.10285]. There are four further projected words with three negative x moves and one positive y move, each requiring a defect. Their total absolute contribution to an ordered gap, including measurement errors, is bounded by (16·.0022·1.011³+.05)ρ < .000723. For any signed residual the variation between any two components is bounded by the sum of absolute path weights. Sorting preserves that bound on gap shifts.

If all three labels differ, the largest gap fraction is at least .9207. With two coincident and one distinct it is at most .5860. This separates the remaining families without link calibration.

## Direct test and scope

The complete N=10 sweep used all 625 normalized functions at d=1,8,32 and the ambiguity pair additionally at 16,19. N=65 used twelve selected functions and the same extra pair. The nearest image is 63 steps away, beyond the four-tick dependence radius of 60 on side 65. Preparations were the linear limit and nonlinear amplitudes ±.001, ±.1, 10⁻⁷. All 11,514 archived runs and one seeded perturbation per run classified correctly. The perturbed copies reuse the same simulations. The error budget still falls as d⁻⁸. A fixed instrumental noise floor, an unverified initial condition or an arbitrary microscopic law invalidates any claim of guaranteed recovery.

Run sh replay.sh for the analytic checks and archived scores. FULL=1 sh replay.sh rebuilds and simulates with C++17. The raw vectors have been divided by the signed launch amplitude. The zero amplitude marker denotes the unit linear control.

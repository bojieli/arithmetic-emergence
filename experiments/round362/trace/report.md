# What five-step arithmetic permits and what it obstructs

The nearest graph failed common transverse fall in R361. We find a rigorous obstruction to repairing all band curvatures by adding homogeneous nonnegative springs of finite strength. A local energy that is a sum of squares bypasses the obstruction through signed coefficients when expanded into pairs. The resulting graph still exposes multiplication to finite-time measurements.

## Trace argument

A link of displacement d=(u,v,w) and central winding t acts on a charged five-component cell by R=XᵘYᵛZᵗ, in a basis with W phase extracted. With wave vector p it contributes J(2I−exp(ip·d)R−exp(−ip·d)R†) to the dynamical matrix. For propagation along a unit vector e define a curvature as half the second derivative of the squared frequency at zero momentum. The neutral slow wave has curvature C=ΣJ(e·d)². Taking the matrix trace gives the mean charged curvature Cbar even when sorted bands cross, provided the sum is differentiated together.

    C−Cbar = Σ J(e·d)² [1−Re tr(R)/5].

The bracket is nonnegative for every unitary R. It vanishes only when R is the identity. Therefore if every J is nonnegative, equality in all directions requires every moving link of positive weight to have trivial transport. In a nontrivial five-counter representation that means u and v divisible by five with no residual winding. Such links cannot connect neighboring transverse residue classes. Additional positive fifth links can make the fractional difference small but never exactly zero on a connected graph of this type. This concerns equal inertia, homogeneous translated pairs, all five branches and comparison with the neutral wave. It does not exclude agreement for a subset, nonuniform cells or different kinetic operators. Acceleration also requires a stationary branch and common background response.

Across 100 seeded oblique stencils per charge the maximum normalized discrepancy in the trace formula after two-step extrapolation was below 7.8×10⁻¹⁰. This numerical check does not assume individual bands are at rest.

## Positive local energy beyond positive pairs

For each unit translation U put V=U⁵ and

    D = (3U⁻⁴ + 24U − 2U⁶)/25,   T = 2−V−V†.
    L = Σ [2−D−D† + T/25].

All weights are shared across labels. D has zeroth moment one and first and second moments zero in displacement. The three coefficients are uniquely determined for these three displacements by those moment conditions. The negative term is required for that cancellation. The Laurent identity

    2−D−D† = (I−D)†(I−D) + (6/625) T²

holds exactly. The Hamiltonian with this quadratic stiffness is local and nonnegative. Every factor U⁻⁴,U,U⁶ acts by the same internal matrix with different spatial phase. Its first two momentum derivatives cancel. T/25 then sets identical curvature in every direction at zero momentum. The finite-momentum errors remain observable. In the first charged block the largest fractional departure of [λ(p)−λ(0)]/p² from unity was .223 at p=.2 and .00401 at .025. Exact equality across a momentum interval does not follow.

## Observer experiment

Change Y to add f(x mod 5) to the counter. Set f(0)=0. This is a calibrated family of 625 rules, with target f(x)=x. Launch the difference between labels zero and one at the origin with zero initial velocity. Read the five displacements at each detector at time one under the continuous free equation q''=−Lq. An input reversal simply changes every sign. Axes, timing, label names and gain are supplied. The test is for unit slope and known rules outside f.

A sixth hop now bypasses the original shortest paths. At (4,1,0) a two-link coefficient survives even on the target. At (24,6,0) the original five-term cancellation is recovered at the earliest nonzero candidate Taylor order, but it is suppressed by .08⁵ in absolute weight and does not force all later orders to vanish. The old and distant receivers together still admit four wrong rules at the tested times and tolerances.

A stronger signature uses detectors (1,1,0) and (−1,1,0). Under the target, reverse the order of all displacements in a path ending at (x,y,w). Every vertical displacement l originally from column j is then from column x−j. Its counter contribution changes from lj to l(x−j). Thus total winding z becomes xy−z modulo five. The two input labels have opposite sign, so the measured response obeys

    u(k) = −u(xy+1−k).

This holds separately at every order, including the diagonal and fifth-step terms. At the two receivers the symmetry centers are 1 and 0 respectively. Test the maximum absolute paired sum divided by two. With full label readings at both receivers the first four powers of the graph already distinguish the target. One detector alone leaves ambiguities.

At time one all 624 alternatives have score above 7.5719×10⁻⁶. This is a bound for the unwrapped lattice, not a fit. int.cpp uses signed 128-bit integer walks for (−25L)^j up to j=12. The row absolute sum is at most 336. All absolute path sums are bounded by 2·336¹², below the signed limit. The commuting W operator is combined by the binomial identity. Positions outside the range capable of returning by power 12 are discarded. certify.py uses a common integer denominator 25¹²·24! and bounds the cosine remainder by (3/2)(336/25)¹³/26! < 1.74×10⁻¹². The factor 3/2 bounds the Euclidean launch norm. The detector score changes by at most the maximum absolute per-label error. Thus an absolute error at most 3×10⁻⁶ and a threshold 3.75×10⁻⁶ suffice. The separate periodic Fourier solver differed from the degree-12 prediction by at most 3.52×10⁻¹⁵ on these readings.

The detector locations were selected after seeing the early failure. This is a mathematical discrimination result for the enumerated family, not a blind recovery of unknown physical laws. The observer test is linear. Large-amplitude nonlinear background effects require separate controls.

## Replay

Run bash verify.sh to compute on cloudml. The primary trace and route output is results.txt. finite.txt reports L=120 versus 240 and each receiver amplitude at L=240. Only the t≤4 scan uses the stated Taylor image bound. checks.txt has receiver indices 0=(4,1), 1=(24,6), 2=(1,1), 3=(−1,1), 4=(2,1). The first flag selects center-only or full paired residual. The next number is how many of times 1,2,3,4 were used. The exact fixed-time bound is proof.txt. The seven-node broad-packet comparison is a distinct control in ../fall.

[Nonlinear extension](nonlinear.md) gives the graph involution, finite amplitude guarantee and sensitivity checks for the same three-node Hamiltonian used for the generated planar clock experiment.

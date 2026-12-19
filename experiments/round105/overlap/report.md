# How long does a slope conceal the first operand?

For the [phase gradient test](../../round104/slope/protocol.md), two launches with different products can give exactly the same transverse-summed neutral record for several ticks. Once the data wave encounters a reference wave, the ambiguity can end. We certified the first difference at tick 9 or 10 for 64 specified pairs, and checked a larger family in which both slopes may be unknown. A calibrated observer often needs a longer observation before the difference exceeds measurement error.

## The exact symmetry before overlap

Use the [three-column arrangement](../../round101/phase/protocol.md) with twist one and L=84. Write δ = 2π/5 and take all input phases relative to α = .342 and β = .731 radians on the first and second senders. The phase slope is kδ per column. Columns 20 and 35 receive integer turns, while the data column x=a receives the additional phase kaδ. With b nonzero choose s in 1,…,4 so 2s ≡ b modulo five. Set

    a′ = (a − ka/b) mod 5,   D = a′ − a.

The division is in the field of five elements. Choose a′ in 0,…,4 and use the indicated integer difference D when shifting the actual column. Consider

    (x, y, w, z) → (x+D, y, w, z+D(y−2s)).

The map is well defined for these coordinate periods. It commutes with the x and w moves and also with the y move because increasing y adds D to the shear. It leaves the B input at y=2s invariant. At y=0 its counter displacement −2sD equals ka modulo five. The data column with slope together with B is therefore exactly equivalent to the unsloped column at a′ together with B. Their sums over x and y of the five-counter mean coincide at every w and time. The transformation would move the reference columns, so it cannot be applied to the full experiment unchanged. An observer retaining x and y is outside this ambiguity.

Let B denote the solution with B alone, P the change on adding the two references to B, and A the change on adding the data column to B. Define M by the complete field U = B+P+A+M. The change A and P at each site vanishes until the respective causal front arrives. Since the nearest reference to column j has distance

    h(j) = min(15+j, 20−j),

the first overlap occurs after r(j) = ceil(h(j)/2) ticks. Until and including that tick the field M is zero because the nonlinear term acts on the previous samples. The transverse-summed difference of complete runs at each w equals the difference of the summed M fields. The first possible difference is therefore at

    t* = 1 + min(r(a), r(a′)).

This is tick 9 except when the distinct columns are 2 and 3, for which it is tick 10. This argument gives a lower bound independently of the amplitudes. It does not by itself prove that cancellation ends at the first possible tick.

## Certifying a nonzero difference

At first overlap the two column-to-site distances can exceed the respective shortest horizontal distances by at most one step in total. All overlap sites must lie on y=0. The contributing path from one column either follows its unique shortest x route or has one additional update. A vertical excursion would cost at least two extra steps. One axial shift or one update at the current site is possible.

Write h = .04 for the step coefficient in this paragraph, p = 1.72, and f(u) = .008 u log(max(|u|,10⁻⁵⁰)). If the horizontal distance is d and the source waveform is v(w,z), the change upon arrival is hᵈ v. One tick later the change is

    (d+1) hᵈ [p v(w,z) + h(v(w−1,z)+v(w+1,z))]
    + Σᵢ₌₀ᵈ h^(d−i) [f(Bᵢ+hⁱ v(w,z))−f(Bᵢ)].

Here Bᵢ is the B-only field at the ith site on the horizontal route at time i. This expression sums the d+1 possible locations of the additional update. The term involving the preceding slice has no path at this order. The B solution is computed independently in coordinates r=y−2s and z′=z−xr. At a contact we sum the mixed change

    f(B+P+A) − f(B+P) − f(B+A) + f(B)

over all shared transverse sites and average over the counter. When a member of the pair has no overlap at this tick its contribution vanishes.

The lower-precision spatial scan selects one candidate w for each pair. The proof then recomputes the entire contact value at this w, including the B solution. The calculation in contact.py uses 60 decimal digits. In certify.py, integer endpoints with denominator 10⁷⁰ enclose the exact mathematical values. Every multiplication and division rounds outward. Twice π uses 32 atan(1/5)−8 atan(1/239) with 55 alternating terms and explicit remainder. The cosine expansion through degree 120 has remainder bounded by 8¹²²/122! on the arguments used here. The logarithm uses power-of-two reduction to [1,2] and 80 terms of twice the atanh series at an argument at most 1/3. Its positive tail is bounded by twice the first omitted power divided by 161 and by 1−1/9. All remainder comparisons are checked with integers. This proof uses the stated decimal phases as exact data.

The [primary comparisons](protocol.md) cover all 64 triples a,b,k with entries 1,…,4. At the first permitted tick every witness interval excludes zero. The largest interval width is below 6.02 × 10⁻⁶⁵. The smallest absolute endpoint exceeds 5.78 × 10⁻²⁴. There are 56 first differences at tick 9 and eight at tick 10. These are proofs of distinct records at the tested parameters. They do not imply that a finite-precision observer can see the distinction.

## Numerical resolution over 24 ticks

The full numerical update uses the exact quotient w−Lz modulo 5L, since simultaneous translation of w by L and z by one preserves all the initial waves. One computation uses ordinary direct updates. The other evolves B, P, A and M as separate quantities. The latter computes the nonlinear differences with log1p when one term is much smaller than another. In particular, if |P| and |A| are each below |B|/4 and far from clipping, the mixed change divided by .008 is

    B log(1−PA/[(B+P)(B+A)])
    + P log(1+A/(B+P)) + A log(1+P/(B+A)).

This avoids subtracting complete background fields. The 60-digit path calculation confirmed the selected first differences to within 4.26 × 10⁻¹⁴ relative. At tick eight ordinary direct differencing showed spurious gaps up to 2 × 10⁻¹⁵ when the mathematical profiles were still identical. Over the full numerical record direct and separated differences agree within 1.2 × 10⁻¹⁴ absolute.

The initial maximum difference over w ranged from 5.79 × 10⁻²⁴ to 2.37 × 10⁻¹⁴. All 64 exceeded 10⁻¹⁵ by tick 16 and 10⁻¹² by tick 19. By tick 24, 61 exceeded 10⁻⁹ and none exceeded 10⁻⁶. These thresholds describe the summed profile. Errors on individual raw measurements can accumulate in summing the 1,250 transverse positions.

## Comparing two unknown slopes

A [retrospective extension](expanded.md) groups launch configurations by b and apparent unsloped label. For each b the zero label has five distinct launch configurations and every nonzero label has four. The slope has no effect at a=0. Comparing different data columns within each group gives 136 pairs, including the primary 64. A second integer interval calculation finds 116 differences at tick nine and 20 at tick ten. The smallest absolute endpoint exceeds 3.82 × 10⁻²⁴.

For two exactly specified records with additive errors bounded by ε per recorded sample, the sets of possible observations are disjoint if and only if their maximum absolute separation exceeds 2ε. Otherwise the midpoint record is consistent with either input. Numerically, using the entire record up to tick 20 separates all 136 pairs at ε = 10⁻¹². At ε = 10⁻⁹ ten pairs remain ambiguous through tick 24. The minimum over pairs of the largest difference observed through tick 24 was about 1.95 × 10⁻¹⁰. These late-time estimates use the separated double-precision trajectories. The interval proof applies specifically at the first permitted tick.

The result assumes the same known reference phases, the same axial coordinate convention, known b and launch time and a detector receiving the transverse sum without delay. It addresses the ambiguity induced by the phase slope. A decoder that must estimate continuous nuisance phases or locate itself could face further ambiguities.

## Replay

Run python3 run.py, python3 contact.py, python3 certify.py and python3 expanded.py in order. Results are results.json, contact.json, certified.json and expanded.json respectively. Use shasum -a 256 -c protocol.sha256 expanded.sha256 replay.sha256 to verify them. Optional python3 acquire.py regenerates the double-precision fields with a C++17 compiler. The .bin files contain 25 frames of 84 mixed and 84 full profile values as native doubles. The .sites files contain w, B, P and A at nonzero first-contact sites. The integer proof uses the selected witness coordinate and the mathematical inputs, independently of the floating-point arrays. Numeric replay checks may vary by compiler.

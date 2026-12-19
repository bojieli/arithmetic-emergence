# R965 | Sharp linear cone for arbitrary shared four-bit motifs

**I independently verified both [R962](../../round962/rotor/report.md) constructions and found a broader family with the same sharp limiting speed .712768189824.** Fix *any* binary sequence, without a prohibition on long constant runs. Replace each bit 0 by 0110 and each bit 1 by 1001. Give every vertex the same resulting stack and the same arbitrary nonnegative initial counter. At each visit use the next local bit to choose the primitive left step X or Y. The stack may be deterministic, periodic, or sampled once and shared. Any starting vertex works.

This distinction matters. Unrestricted shared bits allow randomness between motifs, but they impose exact correlation across vertices. Counters then advance independently on visits. The proof does not cover independently sampled stacks or independent initial phases. The original R962 bit rule is included because t₄ⱼ₊ₖ=tⱼ XOR parity(popcount(k)) for k=0,…,3. The walker and the separable copying of each axial word into a static medium remain supplied assumptions.

## Original constructions and arithmetic checks

[walk.py](walk.py) defines the group and both walkers afresh, imports no project walk code, and uses the integer stiffness numerators 81,169,324,484,841 over 400. It checks both published tables entry by entry up to row order within each label. The table hashes and finite transition checks are in walk.txt (`walk.txt`).

For the original bit rule started at zero, the first checkpoints where the root has been visited 4j times are steps 0,160,660,1140,1660. From j=2 onward the vector of all counts minus 4j is a function of the two preceding macro bits. The six allowed nonconstant triples give transition lengths 480, 500 or 520. Exhausting every no-triple binary extension until the suffix 01 next recurs gives just four returns.

| Bits including both endpoints | Length | Visits per offset |
|---|---:|---:|
| 0101 | 1000 | 8 |
| 01001 | 1500 | 12 |
| 01101 | 1500 | 12 |
| 011001 | 2000 | 16 |

The common suffix is 446 symbols long. The supplied label cuts range from 0 to 440, so rotating a segment by taking that suffix from the previous segment gives exactly the tested words even across changes of type. The suffix immediately *before* checkpoint 1660 also works. The earliest shifted partition starts at step 1220. The itinerary cannot be eventually periodic since the root recurs and its stack is not eventually periodic. This aperiodicity conclusion concerns the original sequence. It need not apply to the stronger family.

In the marked-root variant the first two excursion pairs take 30 and 230 steps. Either initial order produces the same off-root state at each checkpoint. From then on both 250-step alternatives are uniform and restore the off-root state. Concatenating them in either order gives exactly the supplied 500-step words.

The first enclosure (`log.txt`) passed all 500 all-vertex and 250 marked-root columns at 25,733,952 adaptive endpoints and 4,047,285,070 transfer steps. The second enclosure (`fractional.log`) below passed another 1000 columns at 16,194,533 endpoints. Run `sh replay.sh` in this directory with clang++ and the local R408 Python environment. All scripts use local CPU. The large intermediate transfer tables are generated in a temporary directory.

## Why arbitrary shared motifs also work

Write the initial count as 4K+r. Discard the first K macro bits and give all local counters initial value r. Checkpoint j is the next root visit when its counter has value 4j. For a two-bit state ab let d(ab) denote the deficit vector at that checkpoint. The four candidate vectors come from the original finite prefix in [walk.py](walk.py). They are certified by induction, independently of how that prefix was chosen.

* [shifts.py](shifts.py) checks all four r and all eight possible three-bit prefixes. At the first checkpoint j=2 the vector is d(ab) with ab the first two bits. This takes at most 660−125r steps. No later bits are read. See shifts.txt (`shifts.txt`).
* [unrestricted.py](unrestricted.py) checks all eight transitions abc, including 000 and 111. Every local counter read is between 4j−8 and 4j+3, where the three specified macro bits completely determine the symbols. After four root departures the next vector is d(bc). Thus each step between checkpoints emits a fixed spatial word E(abc). Its vector of occupation numbers is 4·1+d(bc)−d(ab). This alone gives bounded discrepancy uniformly over the infinite trajectory.

Waiting for the return of 01 would fail on an infinite run of zeros. Individual transitions need not have the same occupation either. I instead partition each label's **transfer** at a fraction of an edge. These cuts are bookkeeping devices only, with no new bond, timing, or actuator in the underlying walk.

Let rₚ=400/q(pg) be the resistance at offset p for label g, μ its mean over the 125 offsets, and δₚ=rₚ−μ. Put F(ab)=d(ab)·δ. Across E(abc) the total resistance minus μ times length is exactly F(bc)−F(ab). The two possible incoming words E(0ab),E(1ab) have a common suffix for each state. A cut moved backward by k whole sites into that suffix changes F(ab) to

    P(ab,k)=F(ab)−Σ_last k δₚ.

Move it farther back by part of the preceding resistance shear. Splitting off resistance λ from the end of this shear subtracts λ from P without crossing a kinetic observation. Choose one target l per label and one k per state such that

    0 < λ(ab)=P(ab,k)−l < r_at_split.

Then every shifted checkpoint has the same corrected imbalance l. Every transition between two adjacent shifted checkpoints uses n kinetic observations and exactly nμ total resistance, even though neither n nor the individual weights are fixed across transitions.

The witness (`blockcuts.txt`) has one row per label. The first column is a percentage f. For each state compute the range of P over 1 through the length of its common suffix. Intersect the four ranges, and interpolate between the endpoints of the resulting interval with fraction f/100 to obtain l. The next four columns give k in state order 00,01,10,11. I searched for these cuts by surveying fractions and testing the quadratic and sampled determinant margins at possible crossings. Only the resulting witness is needed. Its arithmetic is checked with a common denominator 12500 times the LCM of the five stiffness numerators.

A transition has an initial resistance λ(ab), then k entire incoming sites and the next word up to its shifted terminal cut. The last edge uses its full resistance minus λ(bc). The code verifies positivity, strict ordering, and the exact total nμ separately for each of the 8×125 cases. Each n is between 125 and 1000. The first complete transition can be omitted so that every incoming suffix comes from a verified predecessor. The unmatched startup remains bounded independently of K and of the bit sequence.

The scalar transfer is pⱼ=pⱼ₋₁−s uⱼ followed by uⱼ₊₁=uⱼ+s rⱼ pⱼ. Splitting the latter shear into two consecutive positive parts keeps pⱼ unchanged. The two elastic observations contribute exactly rⱼ|pⱼ|² together, and the current Im(conj(u)p) is unchanged across either part. No kinetic term is duplicated. The observation determinant at zero is n·nμ, so the [R953](../../round953/audit/report.md) area estimate is exactly the desired one if D(s)≥D(0) throughout 0≤s≤3. The computable witness and enclosure verify this on each fractional block.

## Rounding and continuum coverage

The [R953 analysis](../../round953/audit/report.md) applies with the following adjustments.

1. [prepare.py](prepare.py) and [unrestricted.py](unrestricted.py) compute the determinant coefficients through order 20 by exact integer arithmetic. The extra initial resistance shear adds λ times the opposite Gram diagonal in the backward determinant recurrence. The small dyadic endpoint e satisfies e√D₀<.2. The absolute omitted terms are bounded by 3200 D₀¹² s²² using binomial(25,3)=2300 at degree 22 and a tail ratio ≤(26/23)/5. The quadratic term dominates the higher terms through e. At higher frequencies the unchanged stationary-minimum test with q≤.11 excludes any dip between certified endpoints.
2. [certify.cpp](certify.cpp) accepts up to 2000 layers. With at most 2020 binary64 rounding factors, the entrywise error against the Gram of computed rows is below 3×10⁻¹³ times the trace. The determinant subtraction uses a conservative 12×10⁻¹² trace² deduction. The adjacent-determinant residual multiplier of R953 needs at most 1.3×10⁻¹³ times the row-square sum plus one. The code uses 2×10⁻¹³ times the sum plus two. The number of rows is already accounted for by that sum.
3. [fractional.cpp](fractional.cpp) starts with the extra observation of the incoming p and applies its first resistance shear before any kinetic kick. The first two unweighted rows are (0,1) and (1,sλ). Swapping the coordinate order if needed leaves all absolute minors unchanged. All observation weights lie between .002 and 5, so conjugating the residual matrix costs at most 50. With the local residual norm bound 3×10⁻¹⁴√H from R953, the determinant square-root multiplier requires at most 51·3×10⁻¹⁴ H. The code uses 2×10⁻¹² times the computed row-square sum plus two. The two-row Gram has smallest eigenvalue at least 1/(1/λ+1+9λ) in exact arithmetic. Even using 1/λ<500 and 9λ<45 separately, half this lower bound exceeds .0009. Thus .0009 times trace remains a valid fallback on ill-conditioned prefixes including rounding of sλ. Positive fractional inputs are emitted as round-tripping binary64 decimals.

These are analytic rounding bounds for IEEE binary64 with nearest rounding and no fast-math reassociation. The low-frequency rational and finite-state checks do not use the floating propagation. The verification concerns the exact decimal stiffness table.

## Startup and energy conclusion

Apply [R949](../../round949/oblique/report.md) in the separable linear medium. Near zero scaled frequency the primitive of μ⁻¹r−1 remains bounded by the deficit identity, including finitely many startup bonds. On retained longitudinal channels s≥δ>0 compare with exact transfer on each bounded fractional block. An additive residual occurs only at the kinetic kick, so it is assigned once. Fractional cuts preserve the exact elastic-energy sum. All block lengths and transfer norms are bounded uniformly in the choice of bits. The current bound is μ⁻¹ᐟ² after summing blocks and then summing squared current components in the three directions. The two transverse operators can be resolved by the spectral theorem without a periodicity hypothesis.

One can join two forward arms across a fixed finite bridge. Count the reflected arm in its outward orientation, discarding enough central bonds to avoid overlapping kinetic sites. For longitudinal square-summable w and residual ρ, current increments have magnitude at most |wⱼρⱼ|/δ. Since current tends to zero at infinity, its supremum is bounded by ‖w‖‖ρ‖/δ. The aggregate contribution of a bounded set of unmatched bonds therefore vanishes as the residual tends to zero. Their energy can be dropped by positivity. At low frequencies a fixed number of exceptional slices has vanishing velocity norm by supⱼ‖vⱼ‖²≤2‖v‖‖Δv‖. The same estimate controls arbitrary static edge components in the corrected current.

This gives the limiting exponential energy bound of R949 with any positive slack above c=1/√μ=.712768189824. The bounded primitive supplies the matching smooth-pulse lower test in R962. No nonzero mesh has strict finite support. The argument does not infer a physical walker from the equations, remove transverse copying, or guarantee the high-frequency bound for independent local stacks.

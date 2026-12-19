# Does a common limiting speed require noncommuting operations?

**No, under the preparation assumptions of R962.** Two commuting offset systems attain the same sharp speed 0.712768189824 as the finite Heisenberg construction. Each uses the original five local speeds and the previous-visit rule. Both are aperiodic. The all-frequency upper bound uses the same transverse copying, static coefficients and amplitude assumptions as [R962](../../round962/rotor/report.md). This is a test of the need for the group law in spatial transport. It gives no self-organization result.

## Intervention and controls

Use [R718](../../round718/mixing/cell.py) with its unchanged seed 718, 25 copies each of 81, 169, 324, 484, 841 divided by 400 for stiffness. Replace the left offset permutation by addition on the following groups. Each axis independently walks from zero, emitting its current offset p, assigning the stiffness of p+g to label g, then moving by X for an odd binary digit sum of the number of previous visits to p, Y for even. Keep the rule for copying axial sequences and hold them fixed. A commuting internal quartic can also be used with edges X,Y. It is local with the same growth bound and vanishes on equal fields, the properties needed for the upper and lower tests.

| Label set | X, Y | Common speed | Verification |
|---|---|---:|---|
| Z25 × Z5 indexed by 5x+y | (1,0), (0,1) | 0.712768189824 | 750 columns, 21,791,963 certified endpoints |
| Z125 | 1, 2 | 0.712768189824 | 750 columns, 22,495,067 certified endpoints |
| Z125 disconnected | 5, 10 | Five long-wave coefficients from 0.65796 to 0.82735 | Walker restricted to 25 offsets |

The third row gives the speed from each label's mean resistance in a smooth spatial test. On the subgroup of multiples of five both shifts traverse the subgroup, so every four visits per vertex form a balanced 100-step block by the cyclic argument below. The unequal coefficients refer to the spatial operator before internal mixing. No claim about fastest signals in that control follows.

## Finite proof of the partition

Let t(j) be 1 for even popcount and 0 otherwise. Every pair t(2m),t(2m+1) contains both symbols, so no three consecutive symbols agree. The four departures beginning at tally 4j are t(j), its complement twice, then t(j). At the root before departure 4j subtract 4j from every count. From j=1 the resulting vector depends only on t(j−1). The code [gen.py](gen.py) guesses both vectors from a sample and verifies the initial state from zero, then exhausts all four previous/current bit choices, verifying the next vector, checking every tally read lies in [−1,3], and returning to the root at its specified tally. In the cyclic case the vectors are identically zero because a constant step traverses all labels once before returning, for either step. The walk cannot be eventually periodic because the recurring root would then have eventually periodic departures, contradicted by the digit sequence as in R962.

Fix a bit a. Between successive checkpoints with previous bit a there are zero, one or two intervening opposite bits. The deficit vector agrees at the two ends, giving exactly 4, 8 or 12 visits per label in lengths 500, 1000 or 1500. Every label sees the same multiset of resistances r, with mean μ. Hence c = 1/√μ and partial sums of r−μ are bounded. For each a and label, [opt.cpp](opt.cpp) searches a common cut into the preceding shared suffix, enforcing the same shifted partition even where successive lengths differ. Skip the first return before shifting. The excluded prefix is finite. Both choices of a are checked independently. The shared suffix for the product group is 296 or 236 entries, and the cyclic group allows at least 500. A separate [simulator](independent.py) matches each selected interval to its actual 125 translated stiffness sequences.

## From the partition to the speed

The optimization grid only selects cuts. [verify.py](verify.py) uses the exact low-frequency determinant polynomial and remainder enclosure of [R965](../../round965/audit/report.md). The unchanged interval checker in R965 bounds each shifted transfer's energy determinant below by n²μ up to scaled frequency 3, above the maximum spatial frequency 2.90. See product (`cert0.log`), cyclic (`cert2.log`) and independent checks (`replay.log`). The two-direction energy estimate for each bounded block, the finite startup argument and the [oblique bound](../../round949/oblique/report.md) give the upper limit for copied axial words. Bounded discrepancy supplies the smooth neutral pulse attaining it in R962. The local nonlinear extension requires h times maximum amplitude to tend to zero on the fixed observation window. No exact support bound at nonzero mesh is asserted.

Run `sh replay.sh` here to regenerate. The proof uses binary64 enclosure assumptions from R965. Equal occupancy alone would justify the harmonic coefficient but would leave the short-wave bound unresolved. The result establishes two specific alternatives. It does not classify arbitrary permutations or uncoordinated spatial media.

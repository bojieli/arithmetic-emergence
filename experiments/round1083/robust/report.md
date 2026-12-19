# R1083 | Arithmetic under noise and detector loss

**Five arbitrary erasures per row are recoverable with exact data under the regular scalar assumptions.** Much sparser random observations discriminate a small named library at low noise. These answer different questions. With 14 readings per band and bounded errors of .00025, the blinded trial identified all 1,800 in-library cases uniquely and abstained on all 800 held-out cases. The same size samples at .005 error left 118 of 200 native 625-site cases ambiguous. Even complete coverage can be ambiguous under adversarial errors of .03.

## Exact recovery from incomplete rows

[R614](../../round614/uniqueness/report.md) and [R616](../../round616/audit/report.md) identify the abstract group from exact unordered rows under a real symmetric regular group action on a single scalar per site. Use the projectors of the first positive band at 125 and first two positive bands at 625, known ranks 10 and 16 where applicable. Write B(g)=N P(o,g)/r for each band, with source o identified with the group identity. Assume the band is orthogonal to constants as for the original graph. Regularity makes P(o,o)=r/N, symmetry gives B(g)=B(g⁻¹), and odd order excludes nonidentity involutions. Therefore, after removing one source value 1, all multiplicities are even. Moreover

    sum B = 0,        sum B² = N/r

by orthogonality to constants and P²=P. The detector at source is retained here. If its absence is known, insert its value beforehand.

After dropping the source from the multiplicity count, add one copy of each value with odd observed multiplicity. Each is a necessary missing sample. The remaining missing entries now consist of pairs, including any entirely missing bins. For three losses at least one odd bin had to survive and at most one pair remains. In general through five losses at most two pairs remain. Compute s and q as half the deficits in the first and second moments including the source and added values. With one pair its value is s. With two pairs their values are

    (s ± sqrt(2q−s²))/2.

This completes each exact histogram independently, so the R616 group theorem applies whenever the completed rows match native. With six erasures three pairs could be absent, leaving a circle of solutions to the two moment equations for generic deficits. For example, three distinct hidden native bins strictly inside (−1,1) allow small variations preserving both moments. This is a limitation of the moment argument, with no construction here of another admissible group realizing the variations.

[parity.py](parity.py) checks all 25,987 possible missing multiplicity patterns for one through five erasures on native 125 and 500 random patterns for each count and band at 625, deliberately including entire pairs. Rounded checks (`parity.txt`) use true bin identities rounded to 11 places. The largest recovery discrepancy is below 0.000010. Repeated roots make this square-root sensitive, and equality of noisy values cannot be presumed. The exact result and these checks supply no finite-error threshold. R627 and R638 previously used complete rows. Their bounds cannot simply be applied to a partial row.

## Blinded comparison

[Protocol](protocol.md) and generation, scoring, decoding and template arrays were frozen in freeze.sha256 (`freeze.sha256`), whose SHA-256 was sent before scoring as 9e4344ada4e4f5d0b376cf2ca57dd1b63cd53923bf02236612072ce7bb58e9b6. The generator drew a fresh seed and hid truth by uniformly permuting trials in each cell. Only anonymous arrays, N, error radius and library values entered the scorer. The script hashed all decisions (`decisions.sha256`) before decoding. Seed 2971975413101434034. This was automated self-blinding, with no independent lab or human assessor. No model was trained. The parity calculation above was a separate analysis after scoring.

The [templates](models.py) consist of native, the isospectral [R600](../../round600/abelian/report.md) Abelian operator retaining the neutral action, [R614](../../round614/uniqueness/report.md) carry into z, and [R627](../../round627/robust/report.md) optimized order-25 competitors. At 625 add the W carry, which preserves the whole first band, as does the optimized W comparator. Carry means that taking the fifth power of a generator gives a nonidentity central translation. The alternative groups permit signed couplings. These fixed competitors include an exact imitation of lightest-pair mixing and the numerical close fits obtained in R627. The 125 and 625 optimized full-row maximum errors are .053337 and .031018 respectively.

Two models were excluded from the library. One doubles the carry into z at 125 or W at 625, changing the convolution relative to the library's standard carry, while retaining an exponent-25 group. The other keeps the native group and rotates its rank-one charge-one multiplicity projector by .03 radians in representation space. A conjugate rotation keeps the operator real and a unitary rotation of the other multiplicity eigenspaces maintains isospectrality. Both can legitimately produce a histogram outside the bank.

Each trial retained the source and a uniformly sampled subset without replacement of other sites, independently in each band. We added independent uniform errors in [−e,e], then shuffled each band. The source was included anonymously. Compatibility requires every reading to be matched to a distinct template entry with error at most e plus 1e−10 floating slack. Ordered matching suffices by uncrossing. For sorted observations the feasible template indices form intervals with nondecreasing endpoints. Taking each earliest free feasible index leaves maximal room for the remainder. The scorer returns the set of all compatible templates. Ambiguity means native plus any alternative, abstention means no compatible template. With correct bounds in-library truth cannot be wrongly excluded. The test measures how often other templates remain feasible.

## Results

Native-only outcomes out of 200 per condition follow. Remaining native outcomes were ambiguous. Counts include the source in each row.

| N | readings | e=.00025 | .001 | .005 | .015 | .03 | .06 |
|---:|---:|---:|---:|---:|---:|---:|---:|
|125|125|200|200|200|200|200|163|
|125|63|200|200|200|200|180|16|
|125|14|200|200|199|120|7|0|
|125|4|187|186|139|15|0|0|
|125|2|123|116|43|2|0|0|
|625|625|200|200|200|200|106|0|
|625|313|200|200|200|83|0|0|
|625|64|200|200|199|0|0|0|
|625|14|200|200|82|0|0|0|
|625|2|99|48|0|0|0|0|

Aggregated counts (`analysis.txt`) over the 30 equally weighted noise and retention combinations per size and truth, totaling 78,000 blind trials. This weighting describes the simulation grid only.

| N | truth | native only | one rival | several rivals only | ambiguous | abstain |
|---:|---|---:|---:|---:|---:|---:|
|125|native|3696|0|0|2304|0|
|125|known rivals|0|12988|1839|3173|0|
|125|held-out carry|3|475|407|957|4158|
|125|same group rotated|98|363|261|1210|4068|
|625|native|2817|0|0|3183|0|
|625|known rivals|0|16451|2730|4819|0|
|625|held-out carry|1|373|816|1795|3015|
|625|same group rotated|24|303|3|867|4803|

The four native-only calls on held-out carries illustrate residual false attribution. Conversely the same-group rotated control was assigned solely to rivals 930 times. Excluding this native template cannot exclude the native abstract group. In per-condition results (`outcomes.csv`) at N=625, e=.005 and 14 readings, all 800 known rivals excluded native, 94 of those allowed multiple rivals. The held-out carry had 129 abstentions and 71 rival-only calls. Monte Carlo rates at 200 trials have worst-case standard error 3.54 percentage points. Zero failures in 200 trials permits a one-sided 95% binomial upper failure probability of about 1.49%.

## Adversarial loss

Two templates admit some shared observation exactly when their retained entries can be matched within 2e, since each matched pair can emit its midpoint. Sorting both templates and discarding the lower endpoint whenever it cannot meet any remaining value maximizes cardinality. A match of the two maxima 1 can be required without loss by uncrossing. With independent erasures take the minimum matched count across bands for each rival. Add one to the largest such count over the in-library rivals to obtain the minimum guaranteed reading count per band, including source. The numerical calculation (`adversary.csv`) uses 1e−10 comparison slack on doubles.

| N | e=.00025 | .001 | .005 | .015 | .03 | .06 |
|---:|---:|---:|---:|---:|---:|---:|
|125|30|30|60|92|impossible|impossible|
|625|126|214|396|618|impossible|impossible|

Thus at e=.00025 a hostile mask can defeat the 14-site result. At e=.03 both optimized rivals permit ambiguity even with complete rows. Neither claim estimates a worst-case threshold across all regular models. The noisy study assumes known ranks, known N, calibrated normalized responses and bounded errors. It does not simulate the impulse inversion or establish internally available apparatus. [R628](../../round628/response/report.md) and [R638](../../round638/audit/report.md) cover upstream calibration conditions. Systematic loss of high-amplitude sites, correlated masks, or uncertainty exceeding the assumed bound change the random experiment. The exact five-loss result uses no stochastic masking assumption.

Run bash replay.sh 2971975413101434034 in this directory with the existing Python environment for full regeneration. The frozen script checks input hashes, so platform-dependent eigensolver roundoff can block bytewise replay. Original arrays are supplied. Run analyze.py and parity.py separately for the summary and exact-case stress checks.

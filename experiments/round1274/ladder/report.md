# Where the odd powers stop

All 64 batches finished. All 32 overlapping peaks agree with R1268 as printed. Each number below is the median of eight paired exponents when halving from A/512 at dt=.00625. The second wave has harmonic K−r and fixed weighted amplitude 10⁻⁶ relative to the fundamental. K=(N−1)/2.

| N | r=0 | 1 | 2 | 3 | 4 | 5 |
|---:|---:|---:|---:|---:|---:|---:|
|101|1.004|3.000|5.002|2.226|2.000|2.000|
|151|1.002|3.012|5.005|3.097|2.000|2.000|
|201|1.001|2.980|4.989|4.559|2.000|2.000|
|301|1.082|3.066|4.969|6.434|2.000|2.000|

The [original prediction](protocol.md) of 2r+1 passed 24 of 48 size, gap and step comparisons. All cases with r≥3 failed. At r=3 the coarser time step gave 3.988 at N=201, versus 4.559 above. The size of the transition is sensitive to discretization.

## Review against the article and the equations

Section 3 of the [article](../../manuscripts/04-x-article.md) describes how sampled oscillations can sum to one full cycle. My prediction counted two high harmonics and the missing fundamental factors. Even among nonzero raw windings there is an exception. At N=101, nine copies of 45 minus one give 404, allowing degree ten before normalization. Counting still does not guarantee a nonzero coefficient.

More importantly, [paper 05 §2.2](../../manuscripts/05-charge-scaling.md) already describes a lower-order path. For r>0 in this grid, −k−k reduces to 2r+1. Two positive k factors plus that generated mode total N although the original four labels total zero. This permits power two after normalization, suppressed by four powers of the small admixture. The theorem for aligned launches cannot by itself identify the dominant contribution over this finite amplitude range and the sampled phases. At N=101 and r=3 the median slope at A/64 was 7.005 before falling to 2.226 at A/512. The [phase intervention](../../round1275/phase/protocol.md) tests the explanation.

All seed ranges and both steps (`summary.csv`) · Checks (`snapshot.txt`)

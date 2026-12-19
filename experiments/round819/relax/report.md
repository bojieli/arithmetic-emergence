# R819 · Local edits reduce carrier splitting under imposed strain

**Six-step descent improved both stiffness excess and W carrier splitting in all 128 paired 125-step paths.** After 100 sweeps the median W split fell from 1.497% under random edits to .440%. The median number of visited offsets rose from 63 to 95. None reached balance. At 99 of 128 endpoints, enumeration found no strictly downhill replacement of any six steps.

**The local decision depends on field relaxation.** Allowing only the edited six bonds to re-equilibrate with the surrounding field fixed gave zero accepted moves in all 128 starts. The successful rule uses the flux after the whole period equilibrates under a known common strain. That information is present locally in the idealized equilibrium, but requires a drive, scale knowledge and time for equilibration. The original system supplies no evolution rule for changing offsets.

## Matched experiments

The [primary plan](protocol.md) uses the [R718](../../round718/mixing/report.md) H₅ arithmetic, 125 positive stiffnesses b, graph M and primitive left offsets p. A path has L primitive steps on a cycle. Initial words are uniform independent signed X,Y steps rejected until their product is the identity. Starting offsets are independent uniform. The seed IDs in the data (`data.txt`) are i, with RNG seeds 81900000 + 100L + i. For each attempt choose a uniform cyclic position, including windows across the seam. Redraw a six-step subword uniformly from all words with its same product, including itself. Interior offsets can change, but segment endpoints and all outside offsets stay fixed. The marked offset at index zero can change if interior. Every seam is primitive. Reversal steps are allowed.

The neutral control accepts every replacement and preserves the uniform distribution on closed paths by symmetry. Descent accepts only a decrease in K larger than 10⁻¹³. Both use the same starting paths, positions and random quantiles. One sweep is L proposals, with no assumed physical duration. A count-preserving control conditions the replacement on the same number of each of X, x, Y, y. The primary permits changes in those counts. Path histories (`paths.txt`) store each offset as two hexadecimal digits. [Scoring](score.py) verifies seams, conservation when requested and the objective from scratch.

Let U_g=Σⱼ 1/b(pⱼg), K=mean_g L/U_g, and c*²=1/mean_g(1/b(g)). The reported excess is K/c*²−1. The [R816 theorem](../../round816/selection/report.md) shows at h→0 that equality requires uniform offset counts for this list. The test uses no carrier information in the objective. W splitting follows [R815](../../round815/disorder/ensemble.py). Diagonalize diag(L/U) in the 14-dimensional mass eigenspace μ=.1727457514. For curvature eigenvalues λᵢ use the projected [R786](../../round786/speeds/report.md) launch kinetic weights wᵢ. The relative W RMS is

    √[Σᵢ wᵢ (√λᵢ − √(Σⱼ wⱼλⱼ))²] / √K.

The all-branch maximum is the largest absolute √(λ/K)−1 over the separate projections to every graph mass eigenspace. These are low-wavenumber curvature coefficients, with no claim that a massive mode has group speed √λ or that a bound clock obeys the linearized spectrum.

| L | Rule at 100 sweeps | N | Median excess | Median W RMS | Median all-branch maximum | Maximum <1% | W RMS <.1% |
|---:|---|---:|---:|---:|---:|---:|---:|
| 125 | Initial | 128 | .974% | 1.576% | 2.907% | 0 | 0 |
| 125 | Six-step neutral | 128 | .978% | 1.497% | 2.966% | 0 | 0 |
| 125 | Six-step downhill | 128 | .0667% | .440% | .859% | 108 | 0 |
| 125 | Three-step neutral | 128 | .980% | 1.562% | 3.030% | 0 | 0 |
| 125 | Three-step downhill | 128 | .333% | .956% | 1.792% | 0 | 0 |
| 125 | Count-preserving neutral | 128 | 1.047% | 1.581% | 3.038% | 0 | 0 |
| 125 | Count-preserving downhill | 128 | .0823% | .500% | .977% | 71 | 0 |
| 500 | Six-step neutral | 32 | .245% | .812% | 1.503% | 0 | 0 |
| 500 | Six-step downhill | 32 | .00352% | .0968% | .191% | 32 | 18 |

The primary paired downhill/neutral ratios have medians .0677 for excess and .2972 for W RMS, meeting the twofold reduction and 90% improvement criteria. Their 5th–95th percentile ranges are .0404–.1184 and .1876–.4315. After only one sweep W RMS was .837%, reaching .511% at ten sweeps. At 100 sweeps all 128 downhill paths satisfy W RMS below 1%, compared with 2 neutral. The median maximum individual label speed error still reaches 3.65%. With the paths frozen and b independently permuted once with seed 819, W RMS improves in 124/128 pairs but its median is 1.030% vs 1.953% neutral. Material-specific optimization matters. These runs use one stiffness list for selection and one additional list for transfer.

All 128 three-step and 122/128 count-preserving downhill paths have no strict improvement within the specified edit class at the endpoint. At L=500 every relaxed path visits every offset, yet none visits each exactly four times. In 24/32 cases no six-step descent remains. Arrest at this threshold does not exclude escape through equal-energy moves, longer edits or temporary uphill moves. Quantiles, counts and controls (`summary.txt`).

## How local is a successful decision?

For unit imposed strain the equilibrated flux F_g=L/U_g can be read as stiffness times local slope. If an edit changes the total compliance by d_g, the exact change is

    ΔK = mean_g F_g² [−d_g + d_g²/(U_g+d_g)] / L.

Only the changed bonds enter d. One can infer U from the current local flux if L and the imposed strain are known. This exact shortcut assumes h→0 so each channel's flux is constant. The first-order test drops the positive term and accepts a proposed change on the sign of mean_g(−F_g² d_g). The median path then accepts 8,599 changes, 4,490 of which increase K. W RMS remains 1.061%. A [follow-up](followup.md) keeps the quadratic term with denominator U rather than U+d. Median W RMS is .445%, yet 19/128 runs have at least one actual increase. Using half or double the true length to infer that denominator yields .727% and .843%. A conservative sufficient rule uses the lower bound L/max(b) on U+d. No increases occur and median W RMS is 1.162%. Flux results (`fluxscore.txt`).

For a strictly local relaxation test, let A_g sum the original compliance in a window of m bonds containing the edited segment. Fix its endpoint displacements, whose initial difference is F_g A_g. Minimizing only the inside bond energy gives exactly the same expression with A_g+d_g in the positive denominator. Since A≤U, this is an upper bound on the globally relaxed ΔK. All local decreases imply global decreases. The [implementation](buffer.cpp) screens global failures first as an optimization, verifies the bound for every potential acceptance, and checks full-window reproduction of all 512 primary downhill checkpoints. Local decisions continue to assume the medium equilibrates globally between accepted proposals.

| Allowed relaxation span m | Paths accepting any edit | Median accepted changes | Median excess | Median W RMS |
|---:|---:|---:|---:|---:|
| 6 | 0/128 | 0 | .974% | 1.576% |
| 12 | 13/128 | 0 | .974% | 1.576% |
| 24 | 121/128 | 5 | .685% | 1.329% |
| 48 | 128/128 | 15.5 | .270% | .859% |
| 96 | 128/128 | 41 | .102% | .564% |
| 125 | 128/128 | 79 | .0667% | .440% |

Buffer measurements (`bufscore.txt`). A shorter interval pays a larger mismatch cost for matching the old endpoint displacements. A downhill endpoint after full relaxation need not be reachable by instantaneous local energy descent.

## Finite spacing and nonlinear follow-up

On the first 16 paired 125-step seeds, the finite-spacing curvature test (`fs.txt`) found lower neutral K, lower W RMS and lower maximal W branch departure from neutral on every downhill endpoint compared with both initial and neutral-edit endpoints at h=.02 and .04. Median W RMS for neutral edits versus downhill was 1.459% versus .430% at .02 and 1.465% versus .421% at .04. The minimum lower bound on the spatial gap was .3197 at .04, above μ. At .04 the downhill median K excess relative to the h→0 floor is 1.040%, much larger than the limiting result. The path was selected by h→0 energy alone, so this check does not establish monotone descent of finite-h energy along the path. Curvature data (`finite.txt`).

The first three paired initial and downhill paths in r821.npz (`r821.npz`) match the R821 inputs (`../../round821/relaxed/paths.npz`) byte for byte. R821 uses a separate nonlinear test and reports absolute RMS relative to the neutral speed, while the W RMS here measures spread around the coherent speed normalized by neutral speed. R819 assumes a one-dimensional periodic medium, fixed imposed strain and an added rule that can edit its background. It supplies no mechanism for that strain in vacuum, no internal clock to time edits, and no evidence of nonlinear attraction toward these media. A sharper next test would couple proposals to finite-speed field relaxation and account for the work or heat required to cross the local mismatch cost.

Run `sh replay.sh` with clang++, NumPy and SciPy in this directory. Selected checksums (`frozen.sha256`) reproduced on a second local replay. The C++ RNG mapping can depend on the standard library. Use the saved paths for identical selections.

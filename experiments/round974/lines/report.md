# R974 · Independent arithmetic lines separate common curvature from a uniform energy cone

**Independent rows and columns retain one isotropic limiting low-frequency speed, approximately .8413. They lose the sharp uniform energy cone of the copied lines.** Almost surely there are patches supporting smooth pulses at .974423. An exponential bound uniform in launch position and time must allow at least this speed. This is an analytical obstruction for the independent-line model, even though every isolated line has the R962 series speed .712768.

The faster examples are chosen after seeing the environment. They can occur at a fixed physical scale arbitrarily far away, or at shrinking scales inside a bounded physical box. The result does **not** establish appreciable propagation at .974423 from a typical fixed macroscopic source. Nor is .974423 proved optimal for all frequencies.

[Protocol](protocol.md). The earlier [R889](../../round889/plane/report.md) used independent primitive Markov increments. Here each line is a deterministic arithmetic walk with an independently chosen phase, offset and orientation. The new distinction is between effective curvature and the **uniform** energy bound for the same stationary environment.

## What is sampled

At each internal H₅ vertex, apply the [R962 rule](../../round962/rotor/report.md) with all counters initially zero. Emit the vertex as an offset and step by +Y if the binary digit sum of the number of previous visits is even, +X otherwise. The additive word along each spatial axis uses b(pg) for internal label g on a bond with offset p. Neighbors compare the same label. The onboard right-hop graph M and static stiffness list are unchanged.

Take a two-sided stationary law from uniformly shifting a long orbit and sending its length to infinity. The first few startup bonds have zero limiting weight. To see that the frequencies converge, the Thue–Morse macro digits have limiting frequencies for every finite factor. At dyadic length 2^k, each aligned block is a word or its bitwise complement. At the next level each type concatenates one of each, so internal counts for any fixed factor differ only at the single join. Frequencies converge since the successive errors are summable, and a long arbitrary interval can be tiled by such aligned blocks up to two end pieces. In [R965](../../round965/audit/report.md) each successive triple of macro bits emits a spatial block of length 480, 500 or 520. Counts in the emitted sequence therefore converge by weighting each starting triple by its block length and including enough following bits.

Draw each infinite row and column independently from this law, right-translate its entire word by a uniform group element and reverse with probability one half. No further spatial choices are needed. These iid line data supply symmetry that the single deterministic rule alone does not guarantee. Adjacent offsets along each line are primitive. There is no cross-line constraint or shared outgoing frame. The probability law does not rely on line phases mixing under large longitudinal shifts.

## One long-wave limit, with compatibility cost

Translation by repeated (1,1) shifts is mixing for local functions because separated windows use disjoint rows and columns. Hence the entire medium is ergodic. All labels are equivalent in law by simultaneous right translation. Axis exchange and reflections follow from identical independent laws and independent reversals. Thus the stationary energy minimum for each label has the same form κ|e|²,

    κ |e|² = inf_φ E Σ_i b_i |e_i + D_i φ|²,

where the infimum runs over bounded local trial potentials and D is the forward difference. The dual constant-flux plus lattice-curl trials of R889 give the reverse bound for large cut cells. Both trial averages converge almost surely by ergodicity and their seam fractions vanish. Strict convexity and scaled Poincaré give vanishing scaled displacement norms for the centered cell minimizers. For physical side P=2.5 the spatial gap exceeds the graph norm, so the R889 graph estimate forces every true projected mass curvature to κ, uniformly over directions. This is a statement about the k² coefficients of squared frequency.

Let H=1/mean(1/b)=.50803849 and A=mean b=.9495. Completing squares for a unit x load gives an excess above H equal to the minimum weighted squared distance of (H/b_x−1,0) from gradients. The transverse curl has mean square 2 E(H/b_x−1)² by independence across rows. The curl norm squared is at most eight, giving

    κ ≥ H + min(b) E(H/b_x−1)²/4.

Conversely the divergence d of the uncorrected x flux has mean square at least .9384668. Indeed every transition is one of the four signed primitive steps and the uniform right offset makes its starting label uniform even conditional on the step. Taking a descent step along d with the weighted Laplacian norm bound 8 max b gives

    κ ≤ A − min_step E(b_g−b_step·g)² / (8 max b).

Arithmetic checks (`witness.txt`) give **.73630 ≤ √κ ≤ .94536**. Accordingly the common speed is separated both from the series value of the synchronized construction and from the faster patch speed independently of simulation error.

## Cell estimates

[R889's conjugate-gradient solver](../../round889/plane/solver.cpp) solves each of 125 labels and both loads on cut cells. [Sampling code](run974.py) approximates a uniform shift using a 2,048,000-step emitted sequence after excluding startup and end margins. Each trial uses fresh independent draws. Periodic gradients cross the seam while the offset transition there need not be primitive. The infinite-line statements above have no seam. Values are sample means, with standard errors across cells for speed only. The reported branch gap is the largest difference from directional neutral speed across compressed mass blocks at 16 directions, before the finite h graph correction.

| n | Cells | √mean stiffness ± SE | Worst branch gap | Mean tensor principal gap | Median label gap |
|---|---:|---:|---:|---:|---:|
|16|24|.842391 ± .000114|1.786%|.224%|2.963%|
|32|16|.841589 ± .000066|.903%|.126%|1.457%|
|64|8|.841362 ± .000055|.478%|.051%|.801%|
|128|4|.841309 ± .000069|.231%|.029%|.371%|

Results (`run.txt`). The n=128 stiffness .70780 consists of .51104 mean isolated-line stiffness, .13709 longitudinal mismatch cost and .05966 transverse corrector cost. The mean finite graph correction bound in stiffness units is .000724. The RMS divergence residual is below 10⁻⁸. Sampling errors exclude finite-window and seam bias. Removing reversals in a secondary n=64 control gave .841429, and fixing all right translations to identity gave .841197. Similar finite speeds are insufficient to infer all the same limiting symmetries under those changes.

## A supported pattern with faster pulses

Put the identical offset q(x+y) on both outgoing bonds at integer site (x,y), for a two-sided R962 itinerary q. This special relationship is considered **only within a patch**. Write s=x+y, b_s=b(q(s)g). Each label has bounded primitives of H/b_s−1 and b_s−A by the R962 interval discrepancy argument. They are uniform over all shifts and all such itineraries. In the orthogonal directions (1,1)/√2 and (1,−1)/√2 the effective stiffnesses are H and A. The fast direction follows the layers, as in R907. The following explicit construction verifies packet transport for aperiodic layers and controls residuals.

Take a smooth compact-data solution u of the anisotropic continuum equation, constant across labels. Denote physical derivatives by u_x,u_y and set d=(u_x+u_y)/2, p=(u_x−u_y)/2. The limiting physical flux is

    J = (H d+A p, H d−A p),      u_tt=div J.

Use the approximate displacement u+hχ_s d with χ_{s+1}−χ_s=H/b_s−1. Its physical weighted flux on outgoing bonds is (H d+b_s p,H d−b_s p)+O(h). Choose L_s−L_{s−1}=b_s−A and add to the smooth flux J the **exactly divergence-free** discrete curl

    (D_y⁻(h L_s p), −D_x⁻(h L_s p)),

where D⁻ denotes backward difference divided by h. This has the same leading oscillatory flux up to O(h). Dividing by √b gives auxiliary energy edges within O(h) of the weighted gradients, also after a time derivative. Their weighted divergence has error O(h) by consistency of the smooth backward divergence. The displacement, its velocity, and these auxiliary edges thus satisfy the linearized first-order equations to O(h), including the bounded graph term since the leading field is neutral. Initial errors using compatible gradients are O(h). The skew energy estimate then gives physical norm error O_T(h) for fixed smooth data. This argument also works for a bounded onsite perturbation with zero action on the neutral direction. Only the linearized case is needed to rule out a universal cone.

Choose an initially compact right-moving pulse in the fast coordinate and apply a broad cutoff in the slow coordinate. It has speed **√A=.974422906** in a central cylinder up to the desired fixed time by the continuum wave equation. For any proposed speed lower than √A, choose the initial bump narrow enough that a positive amount of kinetic energy lies beyond the proposed front at that time. The discrete solutions retain it by the above estimate. A surrounding patch with a sufficiently large buffer is enough. The elementary 1.45 lattice bound of R934 makes the difference caused by modifying bonds outside the buffer exponentially small. Explicitly, embed both evolutions in the site and edge energy variables. Their generators agree inside the buffer, and their difference has norm O(1/h). Duhamel pairs that difference with the exponentially small exterior norm of the unmodified solution, so the polynomial prefactor is harmless.

[Local check](witness.py) uses an analytic sinusoidal wave with physical wave vector (1,−1)/√2. Over 2400 consecutive layers and all labels, the RMS mismatch of auxiliary and true weighted edges drops from .73144 at h=1/8 to .001429 at 1/4096. The largest divergence error drops from .001236 to 4.72×10⁻⁹. This tests the cancellation, without simulating a rare large random realization.

## How rare can a counterexample be?

For every integer m some length-2m offset word has stationary probability ≥1/(C₀ m) before orientation and right translation. Here C₀ is an absolute constant. Indeed every macro factor of length k lies inside two adjacent dyadic blocks of length between k and 2k. Four possible block pairs and at most 2k starting positions give at most 8k factors. To produce 2m spatial letters requires at most ⌈2m/480⌉+4 macro symbols and a starting position among at most 520 choices. This proves the claimed linear complexity. Each length-m subword of the chosen long word has probability at least that of the long word by stationarity.

Require an m×m square to agree on both outgoing bonds with this length-2m pattern at index x+y. By choosing positive orientation and identity right shift on every line, its probability is bounded below by

    p_m ≥ (1/(250 C₀ m))^(2m).

Different squares along a diagonal with disjoint row sets and disjoint column sets are independent. Almost surely every m occurs somewhere along the fixed launch plane x−y=0. This holds simultaneously for all m. Thus in infinite space one may choose a launch center after observing the medium, take h→0 with patches of m≈const/h sites, and contradict a uniform exponential bound with speed strictly below √A at fixed positive physical time and excess distance.

There is a stronger small-scale statement inside a fixed physical box. Take h=1/n and m=⌊(log n)/(4 log log n)⌋ for sufficiently large n. There are order n/m independent candidate squares along the diagonal and p_m≥n^(−1/2+o(1)). The probability of no success is summable in n. Almost surely, eventually one can launch at a suitable position within the box at each n. Rescale lengths and times by m h and use a fixed small time in these new units so the patch fits the pulse and buffer. The mesh in rescaled units is 1/m and the graph term is multiplied by (m h)², so the same convergence proof applies. Physical amplitude can be normalized for unit energy. At an excess of a fixed fraction of m h the exterior energy fraction stays positive, contradicting K exp(−κ·const·m) for any fixed K,κ>0. This addresses an all-times bound, with shrinking physical times and lengths. It does not prove a faster macroscopic front for typical launch positions.

Conversely, at a prescribed m-square even the less restrictive event of *some* matched diagonal word has probability ≤125^(−2(m−1)). Expose the first row and last column. Together they determine all 2m−1 symbols. Each of the other 2(m−1) lines must match at least one specified site, independently, with probability 1/125. For m=128 the bound is below 10⁻⁵³². This explains why fitting typical long waves and searching for an all-location bound can lead to different answers. It does not rule out other, cheaper fast patterns.

### Limits and reproduction

An iid line ensemble adds phase, orientation and right-shift data on each line. No rule has been derived to select those data from the original scalar dynamics. The construction yields common curvature and a rigorous separation from the speed needed for a uniform exponential cone. It leaves open the best all-frequency speed above √A, a quenched estimate for a fixed source, and whether a deterministic transverse phase law could forbid rare fast patches.

Run `sh replay.sh` with clang++ and the R408 Python environment. The finite tests use CPU only.

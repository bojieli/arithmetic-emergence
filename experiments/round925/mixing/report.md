# R925 · A local deterministic substitution for universal axial and transverse curvature

**A fixed edge replacement rule can recover a common, isotropic curvature without global rotor phase alignment.** It uses a growing cubic lattice. Its convergence is very slow. At side 162 the worst projected branch discrepancy is still 8.54%. A second construction works directly on a fixed lattice with no synchronized hierarchy, using independent local marks and an almost surely finite search radius. Homogeneous input to a deterministic fixed-lattice update has a separate obstruction.

[Protocol](protocol.md). [R913](../../round913/cubic/report.md) coordinated several folded rotor phases. [R921](../../round921/symmetry/report.md) showed that cubic statistics alone can allow unequal label response. Here the key additional fact is that the *joint* limiting distribution of finite patches is invariant under right translation of their offsets. The deterministic construction generates this symmetry from a finite seed. No claim is made that the scalar evolution itself performs the construction.

## Deterministic local replacement

Use H₅, X and Y from R718, and the original positive diagonal stiffness table. Spatial bonds compare the same label on both ends. Each positive bond carries one offset p. Start with a side-two periodic cube in which offsets along each line alternate between identity and X. Everything below also works from an arbitrary bounded periodic seed with primitive adjacency. The side-two seed has the benefit of exact cubic symmetry even at every finite stage.

Each parent vertex j expands into a 3×3×3 block of vertices. Child d∈{−1,0,1}³ has position 3j−1+d, where 1 denotes the all-ones vector. Each positive i edge expands to nine parallel strands, one for each transverse pair of digits. Each strand has three consecutive edges connecting corresponding children at the two parent vertices, through the two intermediate vertices. The offsets are

    p,   s p,   p,
    s=Y when exactly one transverse digit is nonzero, s=X otherwise.

The endpoints retain the parent offset. The internal steps are primitive inverses and the joins inherit primitive adjacency. This also holds at periodic seams. No line-specific choice, random number, rotor word or lookup on an absolute spatial index occurs. The operation knows a parent edge and child locations, iterates simultaneous replacements, and can distinguish the central child and the axes. It needs a cubic refinement structure, an orientation of internal generators, and new storage for each generation. It assigns potentially different offsets to the outgoing bonds of one vertex. It is not a single vertex frame.

The symmetric seed is invariant under coordinate permutations and reflections x_i→1−x_i. The substitution preserves these symmetries because it treats the two ends equally and uses only the number of nonzero transverse digits. Every finite curvature tensor is isotropic in its spatial indices under this seed. [grow.py](grow.py) checks all primitive steps and symmetries through side 162. Occupation covers only 44 of 125 offsets at that size.

## Why the full patch law converges

Frequencies can be analyzed by choosing a uniformly sampled vertex after k replacements. Its k ancestry digits are independent uniform triples. This randomness is solely a device for counting the deterministic array.

**Ancestor of a single incidence.** In direction i let c_i=±1 denote whether one reads the outgoing or incoming bond at the sampled vertex. Under ascent by one level with digit d, the parent incidence sign becomes d_i if nonzero and c_i otherwise. Its label receives a left multiplier only if d_i=c_i. In that event the multiplier is Y when exactly two entries of d are nonzero, X otherwise. These rules follow from the three-edge strand above. [markov.py](markov.py) checks them against complete incident-edge arrays after growth.

**Three simultaneous labels.** Ascend with one chosen incidence on each axis. Keep the three signs and their accumulated group multipliers, appending each older factor on the right. This gives a finite Markov chain on eight sign triples and 125³ multiplier triples. For every digit, multiplying accumulated factors is bijective. Uniform signs remain uniform by independent digit symmetry, hence the independent uniform product on signs and factors is stationary. To prove uniqueness:

- Holding all signs fixed, choose each d_i to be zero or c_i. The all-zero choice is a self-loop. Single nonzero choices multiply one factor by X. A pair of nonzero digits multiplies just that pair by Y.
- Products of pair updates synthesize Y on a single axis. For the first axis use powers 3,3,2 of the pairs 12,13,23. The exponents become (6,5,5)=(1,0,0) modulo five. X and Y generate H₅. Thus every factor triple can be reached while holding signs fixed.
- Other digits can change signs to any desired triple. Correct the multipliers afterward by the preceding fixed-sign construction.

The chain is irreducible and aperiodic. A direct search bounds the cost of one group correction by 45 digits and gives a positive transition between every pair of states within 136 digits including padding by idle moves. The implied uniform probability lower bound is tiny. It is no evidence of fast convergence.

**All six incident edges.** When ascending two opposite incidences of the same axis, the first nonzero longitudinal digit merges their parent incidence signs. The probability of failing to merge after m digits is 3⁻ᵐ per axis. Once merged, newer relative multipliers are fixed and the older common factor is asymptotically uniform, independently across axes. Hence the entire star has a limiting distribution invariant under right translation of both labels on each axis by an arbitrary common element for that axis. It is independent of the parent seed. This argument preserves relative edge correlations. Treating all six edges as independent would be incorrect.

**Finite windows and ergodicity.** A fixed window of radius r lies in a single depth-m vertex block except for an O(r/3ᵐ) fraction of positions near faces. Bonds in that window are determined by the block's parent star and the last m digits. Their multipliers act on the left, preserving the right symmetry. Taking first k→∞ then m→∞ proves convergence of every local frequency. The estimates are uniform in the starting star. Consequently a sufficiently large cube from any further refinement has the same limiting frequencies, by tiling with deep blocks and discarding a vanishing boundary fraction. This makes the translation-invariant patch measure uniquely ergodic on the limiting array hull. It does not imply mixing under distant shifts. The hierarchical address can retain spatial correlations. Cubic rotations and reflections of the limiting law follow by using the symmetric seed.

## From frequencies to propagation

For each label a take the stationary variational energy of a mean gradient e plus periodic or stationary corrector gradients Dφ, with bond coefficient b(p a). Uniform local frequencies suffice for the primal and dual limit argument of [R889](../../round889/plane/report.md). Bounded local trial potentials give the upper bound. Constant flux plus lattice curls of local vector potentials give the lower bound. The two families close to the gradient and divergence-free spaces because the shift operators commute, and at each nonzero frequency the orthogonal complement of the gradient is generated by curls. Ergodicity leaves only constants at zero frequency. Thus the limit is deterministic. Joint right symmetry makes the coefficient the same for every label, and cubic symmetry makes the common tensor scalar.

Take physical side P=2.5, h=P/n, unit vacuum and the low-wave-number curvature first at every n. The unpenalized scaled displacements vanish in mean square. A bounded local potential within ε of the optimum has scaled displacement going to zero. Strong convexity bounds its gradient distance from the minimum, and the scaled periodic Poincaré constant is bounded. The [R907 graph estimate](../../round907/rotor/report.md) then forces the actual 125 mass curvatures to the same limit. The required spatial gap is at least γ=4 min(b) sin²(π/n)/h²>μ_max for all n≥6. This concerns k² coefficients of squared frequency. The theorem does not address finite-frequency fronts, nonlinear clocks or time-dependent offset selection.

The common speed is strictly between the series and arithmetic speeds. For an x load define F=H/b−1 with H=.5080384924 the harmonic stiffness. Completing squares leaves an excess above H bounded below by min(b) times the squared distance of (F,0,0) from gradients. The xy curl has squared operator norm at most eight. On a fraction 2/9 of transverse neighbor pairs the x bond is the middle of its strand and both points belong to one transverse parent. The selector flips between X and Y. Its parent is uniform, so the squared curl contribution gives a lower stiffness increment of .00705545. Conversely two of every three adjacent longitudinal transitions are internal to one strand. The squared divergence of the constant trial flux is at least .651076 in the stationary average. The corrector Hessian has norm at most 12 max(b), hence relaxation lowers the arithmetic trial by at least this divergence energy divided by that norm. Bounds (`curl.txt`) give **.71770 < limiting speed < .96110**. The finite data below cannot locate it precisely.

## Slow convergence and controls

For a uniformly sampled descendant edge the marginal transition is

    Q = (2/3) I + (5/27) L_X + (4/27) L_Y,

where L_s denotes the transition p→s p. The second spectral modulus is .90862. Starting from one parent identity, total variation distance to uniform is .868 at generation 4, .572 at 10 and .162 at 20. It first drops below 1% at generation 44, a width of 3⁴⁴≈9.85×10²⁰ descendants. This is a marginal diagnostic. It is neither a necessary nor sufficient branch tolerance. Exact transition and lineage checks (`markov.txt`).

Grid results (`grid.txt`). The independent-label correctors use a folded octant solve with a mixed sine/cosine preconditioner as in R913. The curvature after projection uses every mass block. The last column bounds worst speed departure from the true neutral, including the finite graph and solver errors. For displacement mismatch Q₀ relative to a common field the stiffness error is bounded by μ_max Q₀/(1−μ_max/γ), with residual corrections as in R913. Independent-label velocities use square roots of stiffness. All 125 labels are included at every listed size.

| n | √mean stiffness | Label speed range | Worst projected gap | Coupled worst gap enclosure |
|---:|---:|---:|---:|---:|
|6|.82760|.4694–1.3747|17.65%|0–94.13%|
|18|.81982|.4976–1.2781|14.15%|0–33.11%|
|54|.81511|.5306–1.1996|11.06%|.10–23.51%|
|162|.81176|.5653–1.1230|8.54%|.88–16.89%|

Replacing both selectors by X preserves exact cubic symmetry and primitive joins. Every offset remains in the five-cycle of X. The array is separable by axis. Occupations on that cycle converge to uniform. Its limiting label speeds span .55102–1.04284 and the worst projected gap is 13.811%. Control (`control.txt`). The difference isolates the importance of joint group generation.

### Follow-up with larger replacement rules

After the slow marginal result, [additional tests](extension.md) replaced each edge by 9³ children, extending the outward walk to four increments and retracing it on the strand. Make every walk depend only on sorted transverse distances. Along centered transverse digits the first moves are X,Y. This permits fixed-sign single-axis X and YX updates and hence Y, giving the same joint symmetry argument. A deterministic index rule uses step (2i+j+k) modulo four in the list X, X⁻¹,Y,Y⁻¹ at outward step i and transverse distances j,k, overriding the first two on the center. Two alternatives select the 58 unfixed entries of the 15×4 lookup once from independent draws, then reuse that table at every scale. They require 116 extra bits each. The separable control uses X,Y,X,Y everywhere.

| Rule at n=162 | √mean stiffness | Worst projected | Coupled enclosure |
|---|---:|---:|---:|
|Separable|.72455|6.02%|0–25.46%|
|Deterministic index|.84355|4.13%|2.19–6.11%|
|Fixed random table 1|.84339|3.08%|1.92–4.22%|
|Fixed random table 2|.84899|3.24%|1.89–4.59%|

Full scores (`fastgrid.txt`). These use conservative uncentered displacement norms for the coupled bound. Faster convergence is paid for by a more elaborate local rule.

As a scale comparison, a separable strand can traverse a translated 125-step R718 Hamiltonian word and retrace it, with endpoints p. Its 251 child offsets visit every group element twice and p once more. A translated 250-step R734 recurrent rotor gives four visits plus one extra p among 501 children. After k substitutions the empirical successor law is uniform mixed with weight L⁻ᵏ on the parent, L=251 or 501. With the side-two initial cube the period-502 Hamiltonian case has worst projected gap .0808% and finite upper bound .663%. For period 1002 the rotor values are .0405% and .361%. Numerical checks (`large.txt`). These controls explicitly encode entire schedules and are separable, unlike the short transverse rule.

## A fixed lattice with local independent marks

There is a locality limit. A deterministic translation-equivariant update on a spatially constant input preserves constancy. A nonidentity primitive offset step cannot join identical neighbors. For a fixed-radius deterministic decoder on iid finite marks, any constant block covering two adjacent input neighborhoods has positive probability. The decoder therefore cannot satisfy all adjacencies almost surely. This excludes bounded-radius decoders from featureless iid inputs. It does not exclude a growing hierarchy, structured correlated initial states or unbounded but almost surely finite coding radii.

[markers.py](markers.py) tests the last alternative. On each bond line attach independent 8-bit priorities. Mark strict minima within five positions in either direction. Consecutive markers are at least six steps apart. Supply each marker a uniform H₅ label and an independent tie bit. Fill an interval using a deterministic primitive bridge between the two labels. The R921 signed adjacency matrix has at least one route for every pair at every length ≥6. For a pair (a,b) choose orientation by comparing the indices of b a⁻¹ and its inverse, and when equal use a fair bit. Choose a fixed path from identity to the oriented difference, then right translate by the starting label. A tie bit can be assigned to the interval's left marker. Its independent fair law is invariant under exchanging the ends. Reflection covariance in distribution and joint right invariance follow.

Marker probability is Σ_{j=0}^{255}(j/256)¹⁰/256=.088969. Mean spacing is 11.24. Independent tests separated by 11 sites bound the chance that a bond needs search radius exceeding 632 by 1%. The radius is finite almost surely. All labels are a translation-equivariant factor of iid marks, hence the limiting law is ergodic and mixing. Choosing the same rule on independent lines along each axis gives cubic symmetry in distribution. The same homogenization argument applies. This requires iid priorities plus log₂125 bits of label entropy and one tie bit per marker. It does not derive disorder internally.

Finite periodic lines with no marker receive one uniformly selected fallback marker. This extra finite-volume step affects 2.10% of lines at n=12, .45% at 24 and zero of the sampled lines at 48. In the pilot (`pilot.txt`), averaging labels 0,34,84 on six n=48 cubes gives speed .88631 ± .00020 sampling SE, and mean principal speed span .00321. All seams are primitive. The same three labels at n=24 over twelve seeds give .88613 ± .00056. The limited samples test consistency only.

## Scope and reproduction

The deterministic construction gives a conditional existence result from repeated local growth with no prescribed rotor phase. The random-mark alternative gives one from a stationary environment with no global address. Both add microscopic rules to orig. Neither demonstrates dynamical attraction under the original scalar evolution or a native generator of physical space.

Replay `sh replay.sh` in this directory with the R408 Python environment and clang++. The scripts reuse R718 group data, R786 mass projections and R725's solver source. All work is local CPU.

# R1098 | Is the rotating memory specific to the arithmetic graph?

**The same finite d=3 bit survived in a model whose only regular symmetry groups are Abelian.** It retained less signal than the native graph. In d=4 even the same initial field and spectrum can yield opposite readout decisions after changing only one conjugate pair of charge sectors.

## Matched comparison

[R1091](../../round1091/memory/report.md) found a recoverable binary signal in two and three spatial dimensions and strong preparation and grid effects in four. The previous [R587](../../round587/control/report.md) isospectral change vanishes on the W-independent sector used here. We instead compare four 125-component systems:

1. The reference Heisenberg graph M.
2. [R591](../../round591/neutrals/report.md) doubles the planar step only on central-neutral modes. It preserves the Heisenberg group and every charged eigenvector.
3. [R600](../../round600/abelian/report.md) replaces M by a convolution on the Abelian group C₅³. Its complete spectrum, neutral action and linear single-site returns agree with M. The lowest-band product strengths distinguish these graphs.
4. A generic isospectral control independently rotates the 25-dimensional complex multiplicity spaces of central charges 1 and 2, with conjugate rotations on opposite charges. The neutral sector stays fixed. The varying diagonal of K (range .09269) excludes any transitive permutation action.

All systems use the same spatial operator, exterior damping, unit inertia, and potential V(X)=⟨X²,K X²⟩/8. Each K=Q M Qᵀ where Q is orthogonal, fixes the constant vacuum and commutes with central shifts. The alternatives allow positive off-diagonal entries, hence signed interactions. These are positive semidefinite energies with the original sign vacua. The constant zero mode is unique. No claim is made that these operators arise from the same positive nearest-neighbor graph.

The [input builder](setup.py) transforms the initial displacement and velocity, including noise, by Q. For the Abelian control, at each fixed y momentum and fixed nonzero central frequency t it sends the jth ordered real planar eigenvector to x momentum jt modulo five, with j starting at zero. The lowest planar eigenvector is oriented positive. The assignment gives the R600 matrix to 10⁻¹². Higher eigenvector phases affect the small noise component. Choosing a particular alignment is an assumption. No outcome was used to select it.

### Why this is a controlled intervention

All linear trajectories coincide after identification by Q. Orthogonality preserves the spatial-gradient energy and kinetic energy. The central-frequency-two Fourier components transform by a common unitary, so their aggregate quadratic intensity and signed current are preserved as well. Waveform comparisons between individual sites need not agree. With u=X−1 the graph contribution to the acceleration with its sign reversed is

    F_K(u) = K u + u (K u) + K(u²)/2 + u K(u²)/2.

Although KQ=QM, in general (Q u)² differs from Q(u²). The constant projection of the quadratic term is exactly ⟨u,Ku⟩ because K annihilates constants. Thus the leading mean-field source is identical for corresponding inputs. For a unit complex carrier Y with KY=m²Y, central charge two and u=Re Y, this mean is m²/2=.086372876 in all four models. The RMS quadratic forces are .22481, .20137, .20959 and .29328 respectively. Matching the leading source does not match higher-order feedback or prove a particular binding mechanism.

### Observable

Use the [R1091 launch and signal definition](../../round1091/memory/protocol.md) for both encoded signs. The Gaussian displacement and velocity are in internal quadrature with m=.41562694, width W, peak .009208151, plus a fixed .001 perturbation. At r=10 take q,p as the central frequency-two coefficients of displacement and velocity at each of 25 planar labels. Use the single local signal J=−4 mean Im(conjugate(q)p)/m, with reference J₀=.00008307717. Correct reads satisfy bJ>.1J₀, opposite reads bJ<−.1J₀. Require at least 96 correct and no opposite readings of 101 per sign b at t=30000 through 40000 every 100. An erasure carries no trusted sign. Both polarities must pass. These deterministic times are correlated.

[Protocol](protocol.md) and hashes (`freeze.sha256`) preceded GPU launch. We use a cell-centered radial flux solver in double precision, with the internal matrix applied by dense matrix multiplication. The main grid has h=1, dt=.1 and outer radius 1600. Refinement uses h=.5, dt=.05 and outer radius 3200. This checks simultaneous changes and supplies no independent convergence order. Exterior velocity damping starts at half-radius. The bit criterion uses no geometry-dependent integration weights. The additional energy fraction is the median energy in radius 100 divided by initial total energy.

## Main results

Entries show the number of correct readings out of 101 for the weaker bit, with zero opposite calls at the designated floor. For every failure here all 101 late readings per polarity were erasures. Main grid unless marked refined.

| d | Width and direction | Native | Neutral dilation | Abelian | Generic |
|---:|---|---:|---:|---:|---:|
|2|70|101|101|101|101|
|3|70|101|101|101|101|
|3|70 refined|101|101|101|101|
|3|50|101|101|101|101|
|3|70 random|101|101|101|101|
|4|70|101|0|0|0|
|4|70 refined|0|0|0|0|
|4|60.62 matched RMS|101|101|0|0|
|4|60.62 matched RMS refined|101|101|0|0|
|5|70|0|0|0|0|

The refined d4 W70 row is a [follow-up](extension.md) to the initial comparison. It removes an apparent native advantage already suspect from R1091. Primary counts (`scores.csv`), extension counts (`extra.csv`) and threshold and numerical checks (`diagnostics.log`) show that the pass patterns in the primary also hold at floors .01 and .5. Without a floor, even both failed d4 matched RMS controls recovered the sign at every sample. Erasure indicates absence of the required read margin, without implying loss of the global information.

At d=3 W70 on the fine grid, the median bJ/J₀ over the late window spans 16.855–16.894 across polarities for native, 16.893–17.006 for dilation, 17.002–17.165 for Abelian and 18.490–19.285 for generic. Corresponding median E100 fractions are around .808, .808, .809 and .793. These calibrated differences are appreciable but well within the same recovery regime. Across all primary launches initial J is identical at saved precision and total energy differs by at most 6.04 ppm relative to native. The dense native solver agrees with the sparse R1091 archive within 1.7×10⁻⁹ in J/J₀ and 10⁻¹¹ in normalized energy for all paired refined 3D and 4D runs.

At d=4, matching the initial RMS radius to d=3 sets W=70√(3/4). Native and dilation end with .862 and .880–.882 in the inner sphere, versus less than .000054 in either Abelian or generic at fine resolution. Their bJ/J₀ medians are 3.87–3.89 and 4.38–4.45, versus at most .000012 in the other two. Almost all the declared contrast survives both resolutions. Each width is a single launch condition, and near-threshold dynamics could be sharply sensitive to small shifts. The d=5 comparison has a single resolution here.

### Which arithmetic hypotheses are tested?

The R600 Abelian construction **also admits the native Heisenberg left action**. At fixed nonzero central frequency its eigenvalues depend on x momentum and central frequency alone. Thus it acts separately within each y plane. It commutes with a shift of z by any function of y. On neutral fields such a shift is trivial. Combining this shear with an x translation yields the Heisenberg generator. The direct permutation test (`symmetry.txt`) agrees to 8×10⁻¹⁶. An Abelian implementation therefore suffices but that comparison alone cannot exclude a requirement of some H action. The generic control's nonconstant diagonal does exclude a regular H action. It retains the five-cycle, common spectrum, force law, vacuum and seed alignment. No comparison here removes every arithmetic ingredient.

### Why nonlinear feedback can differ

In charge sectors one can further separate the quadratic forcing by expanding a rotating wave u=Re(Y exp(−imt)). Its constant and second harmonic sources are proportional to (m²+K/2)|Y|² and (m²+K/2)Y². In the native control the squared amplitudes of Y² in eigenvalues .129194, .452254 and .668552 are .95755, .63770 and .00583 in cell-mean units. Dilation preserves them exactly while changing the nonconstant neutral response. The R600 Abelian control puts all 1.64931 into .129194. The generic control populates five charged levels. Decomposition (`mechanism.txt`) uses the unperturbed launch only. This exhibits potentially discriminating couplings and does not solve the nonlinear evolution or attribute a transition to one term.

## Exact launch control

After seeing the coarse matched RMS contrast we froze [two more controls](match.md). They preserve M on charges 0 and ±2. On charge one, take the 23-dimensional complex orthogonal complement of the two noise vectors from displacement and velocity. Rotate this complement by a random unitary and conjugate the change on charge −1. This fixes the full physical launch, label by label. Q fixes the ideal carrier throughout linear evolution. As [corrected before scoring](correction.md), linear propagation of the noise can leave its fixed subspace, so the full linear solutions remain conjugate and the selected linear readout is unchanged. The input check (`match.log`) verifies maximum initial vector error below 2.1×10⁻¹⁵. Both new diagonals exclude any transitive permutation symmetry.

Results (`matched.csv`) split sharply. In d=3 both rotations pass every sample on both grids. For d=4 with matched RMS size, seed 10981 fails every read on both grids, whereas seed 10982 passes every read on both grids. Fine E100 fractions are .000013–.000027 versus .792–.814. This rules out the particular transferred polarization as a sufficient explanation of the contrast. Changing the response in a sector first accessed by the rotating carrier's second harmonic can decide this test. The rotation also affects subsequent nonlinear feedback, so the comparison cannot isolate emission of a specific frequency.

## An Abelian control that excludes regular H

The overlapping symmetries of the R600 operator motivated a [stricter test](strict.md). Retain its entire neutral and charge-two action and change the Fourier assignment on charge one. For each y momentum independently permute the five x momenta with seed 10983, conjugating the rearrangement on charge −1. This gives an isospectral Abelian convolution and leaves the chosen carrier unchanged. Transform the small noise component by the same Fourier permutation.

For the exact resulting convolution, the offsets (1,0,0), (1,0,1), (1,1,0) are a basis over the field of five elements. Each weight appears only at its offset and inverse. The [interval calculation](rigorous.py) uses rational enclosures of the R600 radical spectrum, the explicit permutation (`strict.log`) and fifth-root cosines. The smallest separation from another weight is greater than .0000412, and the saved floating-point matrix agrees within 10⁻¹². Thus any order-five permutation preserving the matrix and fixing a vertex fixes all six of these neighbors, since its orbits have size one or five. Repeating at every fixed neighbor gives the identity by connectivity. The stabilizer has order prime to five. Therefore the Abelian translations form a Sylow 5-subgroup of the matrix automorphism group. Every regular group of order 125 is conjugate to them. In particular no regular H action exists.

**On both grids this strictly Abelian model recovers the d=3 bit on all 101 reads of each sign.** The fine run (`strict.csv`) has median signed signal ratios 1.599 and 1.379 with inner fractions .301 and .288. The main-grid follow-up (`back.csv`) gives 2.313 and .439 with fractions .323 and .222. The total launch energy differs from native by 4.94 ppm. The pass holds at the prespecified .1 floor despite clear grid dependence in strength. At .5 the main grid recovers only 36 negative-polarity reads, versus 99 on the fine grid. In d=4 at matched RMS size both signs give 101 erasures on both grids. A stable sign at arbitrarily small signal would support a different conclusion.

## Interpretation and replay

These 104 trajectories show that a regular Heisenberg group is unnecessary for this finite d=3 signal. The graph can nevertheless change its strength or change whether a read is possible, particularly in d=4. The examples all supply the central five-cycle, calibrated local read, common spectrum and quartic force. They give no prevalence estimate across quartic systems, no proof of indefinite retention and no inference about which spatial dimension would emerge. None of the alternatives is a positive uniform nearest-neighbor graph on another group.

Run `bash replay.sh` here to verify frozen inputs and rescore saved trajectories. The [setup](setup.py) and [solver generator](build.py) use R600 and R1091 as inputs. To regenerate evolution on an allocated CUDA machine, compile dense.cu with nvcc -O3 -std=c++17 -arch=native and link cuBLAS. Invoke the resulting program with one binary input as argument, feeding plan (`plan`) on stdin. planextra (`planextra`) adds d=4 W70. For the exact launch controls use [match.py](match.py) with the two pair files. For the strict comparison use [strict.py](strict.py) with strictplan0 through strictplan3 and back0 through back3. The back files preserve the fine label in the raw run and change only the numerical parameters, with [scoring](back_score.py) relabeling those rows by their actual grid. All runs used cloudml GPUs 0–3 with modest memory per process. The archived dispatch scripts assume a fresh remote working directory. No other jobs were stopped.

# What a cell-averaged stress tensor can reveal about a product

**The canonical stress of the unmarked multiplet cannot distinguish the first operand at fixed second operand.** This obstruction holds pointwise in the slow coordinates, even with nonuniform envelopes. A prepared reference wave can remove it. With one reference that winds across a slow spatial ring, four simultaneous pressure measurements recovered every tested product modulo five. The total energy remained independent of the first operand.

## Which stress is being measured?

This is a calculation in the smooth limiting scalar theory associated with the [R129 interaction](../../round129/active/report.md). It introduces no dynamical gravitational field. Write U(X,t) for a real field with 625 components indexed by x,y,W,z modulo five. The examples below are homogeneous or vary along one slow coordinate X on a 2π ring. The internal moves advance x, y or W by one. A y step also shifts the counter z by qx. Let P average z and let Mᵢ be half the sum of squared differences over the six internal neighbors at i. Brackets denote a mean over internal components.

The critical temporal cell has values e=(a,2−a,2−a,a) with a=2/[2+.04 f′(84.79318771573914)] and f′(u)=.2 log|u|−.8. Define Z as the reciprocal of the mean of 1/(eₙeₙ₋₁), D=mean(e²)/Z and κ₀=.20890894205034952. The temporal coefficient D is about 1.00000927. Set c²=(1+κ₀)D and B(s)=mean[e² b(es)]/mean(e²), b(s)=s/√(1+s²). Use γ=.001.

In units with canonical kinetic coefficient one, the energy components and stress are

    K = ½ ⟨U_t²⟩,        G = ½ c² ⟨U_X²⟩,
    V = D κ₀ ⟨[½−γ B(PU)] M⟩,
    E = K+G+V,           F = −c² ⟨U_t U_X⟩,
    P_parallel = K+G−V,  P_transverse = K−G−V.

Here F is energy flux and the canonical momentum density is F/c². The equation is U_tt=c² U_XX−∇V with the component-mean inner product. In the [five-residue quotient](../../round129/joint/report.md) the blended unit and fourth paths reduce to the same internal difference. The leading interaction has no slow-gradient term. The microscopic S⁶/6 restoring energy is higher order in this amplitude scaling. These choices concern the leading continuum model and do not certify its accuracy at finite spacing.

## Exact obstruction without a reference

Set δ=2π/5. Begin at rest with

    A = .1 f_A(X) 1{x=a,y=0} cos(δz),
    B_write = .1 f_B(X) 1{y=b} cos[δ(z+W)].

For a fixed b, the permutation

    (x,y,z,W) ↦ (x+a,y,z+qay,W−qab)

preserves all internal moves and transforms the zero-column preparation into the one at column a. It commutes with the counter average and every slow derivative. Consequently it intertwines the full equations. Every canonical stress component is unchanged after the internal sum. This holds for arbitrary fixed slow envelopes f_A and f_B and their time derivatives. It also holds for any observable invariant under this permutation. A comparison program applied after that information has been discarded cannot recover it.

The largest observed unmarked discrepancy over permutations was 7.70 × 10⁻¹⁸ or less, including runs with a varying envelope. The theorem concerns changes of a at fixed b. Dependence on b alone can remain.

## A uniform internal marker distinguishes phases across preparations

The [first protocol](protocol.md) adds .05 cos[δ(W+k)] to the initial field, with zero initial velocity. It is a freely evolving neutral component. For a fixed marker k=0, reflection maps a to −a, so one pressure trace at this phase retains a sign ambiguity. Instead run five controlled preparations, k=0,…,4. If pₐ(k) is the pressure at a fixed event, the shear now gives pₐ(k)=p₀(k−qab). Reflection makes p₀ even. Thus

    Y = (2/5) Σₖ pₐ(k) exp(iδk)
    readout = 3 round[arg(Y²)/δ] modulo five.

Doubling removes an unknown real sign. The phase argument does not guarantee measurable |Y|. If the marker co-translates with the shear, the stress is again unchanged, as confirmed within 5.43 × 10⁻¹⁸.

At t=.8 with homogeneous slow profiles, all 75 pressure tests passed both 10⁻¹² and 10⁻¹⁰. This includes 25 ordinary products, 25 reversed twists and 25 zero-twist checks. All 58 omission or zero-coupling controls were silent. The weakest pressure harmonic was 3.84 × 10⁻¹⁰. Kinetic energy alone also passed all 75. The pressure response sums information from five distinct preparations.

For b=0 the rows overlap. For b=±1 a single internal link joins them. In those cases the initial interaction energy can already distinguish marker phases. For b=±2 there is no shared edge. Their mixed energy is zero initially and the homogeneous total energy remains blind forever. Consequently only 45 of 75 homogeneous total-energy measurements passed. At nonzero time the two energy components can vary oppositely while conserving their sum. All thirty b=±2 pressure responses were silent at launch and readable by t=.4.

With both envelopes 1+.25 cos X at q=1,b=2, local energy can change by transport. On a 32-point ring at X=0,t=.8, its harmonic was 2.64 × 10⁻¹¹ and that of K+V was also about 2.64 × 10⁻¹¹. The longitudinal pressure harmonic was 4.81 × 10⁻¹⁰. All five products were recovered at 10⁻¹², whereas the integrated energy harmonic was below 2.07 × 10⁻¹⁹. At 16 points the local energy harmonic was 2.61 × 10⁻¹¹.

## One trajectory with a spatially winding marker

A [second experiment](winding.md) replaces the five preparations by a single physical reference .05 cos(δW+X) at t=0, again released from rest. The arithmetic inputs remain independent of X. The internal shear followed by the slow displacement X↦X+qabδ preserves the reference. Consequently the pressure profile becomes pₐ(X)=p₀(X−qabδ), and the same decoding formula applies to twice its positive-exponential first Fourier coefficient in X. The ring grid is a multiple of five so the relevant translations are exact. The coefficient is now a property of one solution.

At t=.8 a 20-point ring gave 75/75 correct pressure readings. Four samples at 0, π/2, π and 3π/2 in place of the full profile also gave 75/75 at both thresholds. The four-sample estimate can alias higher harmonics. Its weakest active magnitude was 2.19 × 10⁻¹⁰ and the strongest of 58 controls was 3.74 × 10⁻¹³ or less. The full spatial harmonic of local energy gave 75/75 at 10⁻¹² and 45/75 at 10⁻¹⁰. The full harmonic of K+V gave those same counts.

For the fully separated a=b=2 case, the pressure magnitude changed from 2.198 to 2.188 to 2.186 in units of 10⁻¹⁰ on 20, 40 and 80 points. Spatially integrated energy at fixed b varied with a by at most 1.09 × 10⁻¹⁸. Shifting the reference alone by +δ changed all 25 ordinary readings by −1 modulo five. Pressure at X=0 alone still failed to distinguish a and −a. The reference and its orientation are part of the preparation.

## Numerical checks and limits

The real-field solver integrates the centered spatial discretization by classical fourth-order Runge–Kutta. It uses incident half-edge gradient energy. The exact semidiscrete face flux is −c² times the mean of the forward spatial difference multiplied by the average endpoint velocity. The largest measured local energy-balance residual in the winding experiment was 6.59 × 10⁻¹⁸. Mean energy drift was below 2.42 × 10⁻¹⁴ there, and below 9.39 × 10⁻¹⁴ across the first study including coarse time checks. An undirected-edge directional derivative agreed with the force to 3.94 × 10⁻⁹ relative at increment 10⁻⁴.

An independent solver uses one real mean and one complex counter amplitude, undirected edge fluxes and a fourth-order symplectic composition of Verlet steps. These modes close exactly for the writes and reference. At a=2, q=1 and all five b in the homogeneous and winding cases, it reproduced the complex pressure harmonics at t=.8 within 7.36 × 10⁻¹⁹ and the energy harmonics within 6.00 × 10⁻¹⁸. This compares implementations of the same limiting theory.

The marker converts a previously hidden internal phase into a spatial stress variation measurable relative to a prepared origin. The calculation does not demonstrate gravitational transmission, an autonomous reference, or the ability to reconstruct the product from the total energy of the unmarked system.

Run `sh replay.sh` for archived calculations and the independent solver, or `sh replay.sh --fresh` for a complete rebuild with C++17 and Python 3. Each archive follows its acquisition script and stores four samples per launch in little-endian binary64. Per spatial point the fields are K,G,V,F and, for winding.bin, the local balance residual. The reported integrated energy uses the spatial mean. The clean replay matched all recorded hashes.

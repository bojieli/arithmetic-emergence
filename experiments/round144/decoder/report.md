# What can the clock tell us after the sender modes are removed?

A clock can lose its axial address and still reveal a product if the two senders share a phase convention. If their relative phase is also unknown, **five different products can give exactly the same projected clock history**. A measurement of the full transverse clock pattern recovered both inputs in these simulations when it had an additional spatial reference. Multiplication in that last test was performed by the analyst.

## What the receiver gets

We used the [R141 modal experiment](../../round141/modal/README.md), with sender amplitude 1.5, clock amplitude .15, spacing .025, 4,800 axial sites, coupling .001 and the 24-pass clock smoothing. At t = 34 the numerical intervention sets the first counter harmonic F and the neutral field to zero on both time slices, retaining only the second harmonic R. Evolution then resumes. The receiver sees only R at times 34.1 through 50. It has no sender-mode samples before or after the intervention. These are full-ring measurements. No claim of autonomous erasure, isolated storage in a small region or finite-speed communication follows.

Write ζ = exp(2πi/5), δ = 2π/5 and use x,y modulo five for the transverse coordinates. The first sender enters at x = a, y = 0. The second enters on y = b with phase ζ raised to w + p, where w is the integer axial index measured from the launch midpoint and δp is its relative phase. For noninteger p we use the continuous factor exp(iδp). The receiver's known transverse clock pattern is

    ψ(x,y) = d(y) ζ^(−2xy),
    d(0) = 1 and d(y) = (√5 − 1)/4 otherwise.

The ordinary axial detector projects R onto ψ and examines the period-five Fourier coefficient I of its intensity. It uses the original cosine-power windows of radii 1, 2 and 4 with integrated intensity at least 10⁻⁶ and relative contrast above 10⁻¹². A window calls 3 round[arg(I²)/δ] modulo five. A reading needs three consecutive unanimous samples. We used the circular center of R intensity so a translated pulse can cross the ring boundary.

## An exact obstruction with unknown relative phase

For any integer shift s the magnetic translation acts as

    F′(x+s,y,w) = ζ^(−sy) F(x,y,w)
    R′(x+s,y,w) = ζ^(−2sy) R(x,y,w)
    m′(x+s,y,w) = m(x,y,w).

The y-link in harmonic r contributes ζ^(rx). Translating x by s multiplies that link by ζ^(rs), exactly canceled by the difference in the two endpoint phases. The x and axial links have the same phase at both endpoints. All link norms, the neutral source and the filtered scalar law therefore transform covariantly. The two-slice deletion at t = 34 commutes with this transformation. So does subsequent evolution.

The initial clock pattern is unchanged in the translated coordinates. Sender A moves from a to a+s. Sender B keeps its b and its phase index changes from p to p−sb. The product changes by sb. Meanwhile the factor in R′ cancels the factor in conjugate(ψ) when projecting, giving precisely the same projected field at every w and every time. The circular center, gradients of the projected pattern and any number of subsequent axial snapshots cannot break this equality.

Set b = 1, a = 0,…,4 and p = −a. These are five different answers in one equivalence class. An estimator based only on that common history can be right on at most one of them, or 20% on a uniform selection. The same bound holds for any full-field estimator required to be invariant under this magnetic translation. A tagged transverse axis or a shared counter convention changes the observation problem.

Independent simulations of all five cases returned the same axial label 0. At t = 40 and 50 we compared all 120,000 complex R values per snapshot after applying the transformation. The largest pointwise discrepancy divided by peak amplitude was below 6.9 × 10⁻¹⁴. This checks the implementation. The impossibility statement follows from the symmetry, independently of numerical precision.

## Removing an unknown axial address

Moving all samples by m sites rotates I by ζ^(−m), shifting the raw answer by −m modulo five. A site index relative to the present center also contains the clock's physical travel since launch. An empty-clock calibration separates those effects. For each observed field form the circular first moment

    C = Σw exp(2πiw / 4800) Σx,y |R(x,y,w)|².

Convert its argument to site units. Subtract the circular position of a separately evolved empty clock at the corresponding time and round to the nearest integer modulo 4,800. Add this offset to the axial label modulo five. This procedure assumes that the active clock has deviated from the empty reference by less than half a site. It cannot correct an independent unknown phase of one sender.

For five ordinary phase-locked launches with a = 2, we relabeled the axial sites by independently drawn integer shifts. The raw answer was correct once. Using the current center as zero gave three wrong readings and two abstentions. Subtraction of the matched empty-clock center recovered all five products at t = 34.3. In the 25 additional launches with one independently drawn nonintegral phase and axial offset per pair, all offsets were again recovered. The worst residual was .000502 sites or less. Yet only 2 of 25 corrected axial labels gave the correct product. This sample count illustrates the ambiguity. It does not estimate a universal success probability.

## Reading the transverse pattern with extra reference information

Given marked transverse coordinates, record the 25 intensities

    E(x,y) = Σw |R(x,y,w)|².

This discards the axial origin exactly. At each time we separately measured the empty clock E₀, sender A alone at zero and sender B alone at each of the five positions. Define A₀ and Bᵦ as the corresponding changes from E₀. A translation of A₀ by a sites gives Aₐ. For each candidate pair compare E with

    E₀ + Aₐ + Bᵦ.

We use Euclidean distance without fitted weights. Additivity is an approximation under test. A nonlinear interaction could have spoiled it. None of the pair trials served as calibration examples.

At times 34.1, 36, 40, 45 and 50 this procedure recovered both inputs in all 25 nonintegral-phase launches. We then removed the supplied time index and compared against all 160 recorded frames and 36 input combinations per frame, including omissions. The joint search recovered the frame and both labels at all 125 test snapshots. These are repeated observations of 25 simulations. The nearest-versus-second-nearest distance gap was as small as 8.59 × 10⁻¹⁰ times the observed intensity-vector norm. By the triangle inequality, an observation perturbation below half that gap preserves the choice with exact templates. That small sufficient bound offers little assurance about noisy measurements or uncertain calibration. No off-grid times were tested.

For the five conventional runs it also sufficed to match each E to the nearest empty intensity pattern to select the frame, before applying the axial positioning correction. All 800 frame indices were identified on this fixed time grid.

## Can the clock itself mark x?

Suppose the ring has a shared counter phase convention across y, a known y origin and a known orientation. Compute

    G(x) = Σw R(x,1,w) conjugate(R(x,0,w)).

The launch winding predicts arg G(x) ≈ −2δx. The inverse of −2 modulo five is 2, so assign x = 2 round[arg G(x)/δ] modulo five. This removes a plain cyclic relabeling of x. An arbitrary common counter phase cancels. A phase convention that varies between y rows changes the inferred mark.

We tested the five symmetry-counterexample launches at two times under all five cyclic relabelings. The largest departure from a multiple of δ was 4.09 × 10⁻⁹ radians. Registration followed by the transverse template measurement recovered 50 of 50 products for plain relabelings. With the compensating magnetic twist applied, only 10 of 50 were correct. In every case the inferred product changed by exactly the twist shift for b = 1. These 50 observations are transformations of ten simulated snapshots. The gradient test was restricted to that set.

The three distinct resources are now explicit. An empty-clock trajectory can supply the axial reference. A phase-locked source pair can fix the projected product convention. A common transverse counter calibration can expose small signatures of the individual senders. The last technique gives an external receiver enough information to reconstruct operands. It cannot by itself demonstrate a phase-independent multiplication operation in the clock.

## Reproduction

The [initial protocol](protocol.md), [time search](timing.md) and [gradient test](mark.md) document the sequence. Run `sh replay.sh` to regenerate the C++17 simulations and Python analyses. Run `sh replay.sh --score` for the stored-record analyses. The full-field comparison and gradient test require the full simulation because their temporary complex snapshots are discarded. See axial and transverse scores (`summary.json`), blind timing (`blind.json`), symmetry residuals (`symmetry.json`) and gradient registration (`marks.json`).

# Two transverse receivers can identify a constant plaquette increment

In the linear continuum grating model, two receivers can decide exactly whether the counter increment round each elementary transverse square is constant and nonzero modulo five. They can do so even when the five counter labels are permuted independently at each reading. This exact result uses coefficients arbitrarily close to launch time. Finite sampling and noise can erase the difference, as the numerical experiments below demonstrate.

## What is measured

An x step preserves the counter. A positive y step at x adds f(x) modulo five and the reverse step subtracts it. The rule is periodic in x with period five. Its square increment is f(x+1)−f(x). A constant nonzero increment is equivalent to f(x)=ax+b with a nonzero modulo five. Among 3125 rules, 20 are affine with nonzero slope and 3105 are alternatives. We identify membership in the affine family, not the slope, the additive offset or unrestricted arithmetic.

Use a repeated transverse grating with an impulse at (x,y)=(0,0) modulo five in a single counter label. Its W envelope F is continuous and even with F(0)=1. The initial velocity vanishes. Let L be the positive transverse graph Laplacian on 5×5×5 states including the counter. Each state has degree four. The continuum equation is

    ∂ₜ²u = c² ∂W²u − μ Lu,   μ=αK₀,   c²=α(1+K₀).

The two inner receivers are (x,y,W)=(1,1,0) and (−1,1,0). Each sees the five real components, possibly in arbitrary order and multiplied by a common nonzero gain that may vary with site and time. Divide each five-vector by its own sum. This requires exact values near launch where the signal is weak. The same procedure need not tolerate additive backgrounds, independently varying gains on each component or a different initial state. Time and μ are assumed calibrated.

## Exact result with scrambled labels

A change f→f−f(0) only shifts counter labels by a quantity proportional to y. Thus set f(0)=0 and take the initial counter as zero. Write eⱼ for a unit counter vector, a=f(1), b=f(−1), d=f(2). Let Pₘ be the five-vector at the positive inner site obtained after applying Lᵐ to the impulse. Direct counting gives

    P₀=P₁=0,
    P₂=e₀+eₐ,
    P₃=12P₂,
    P₄=106P₂+e₋ₐ+e₂ₐ+e_b+e_d.

For example, the two length-two paths make their y step on opposite sides of the unit square. For P₄ expand L=4I−A with A the adjacency matrix. The two-step contribution has coefficient 96. Four-step walks contribute another ten copies of each short-path label and the four displayed singletons. The code checks these identities on all 625 normalized rules using integer counts.

The early field is a sum of scalar coefficients hₘ(t) times Pₘ. For m≥1 the cosine shift formula, expanded in the transverse eigenvalue, gives

    hₘ(t) = (−μ)ᵐ t ∫₀ᵗ (t²−s²)ᵐ⁻¹ F(cs) ds / [2²ᵐ⁻¹ (m−1)! m!]
          = (−μ)ᵐ t²ᵐ/(2m)! [1+o(1)].

Continuity near zero suffices. Since P₃ is parallel to P₂, the first change in relative label weights is determined by P₄. Its five entries sum to 216. Dividing by the measured sum gives

    u / Σu = P₂/2 + (μ² t⁴ / 3360)(P₄−108P₂) + o(t⁴).

In particular the unknown shape F cancels through the term used by the test. The positive and negative receivers may be sorted separately at each time. For an affine rule there are two leading entries of size 1/2, so a≠0. Their corresponding entries of P₄ are both 106. The remaining three entries of P₄ form the multiset {0,2,2}. In the counting identity this forces the unordered relation

    {b,d}={−a,2a}.

At the other receiver the same test gives {a,f(−2)}={−b,2b}. If b=2a, then a would have to equal −2a or 4a, both impossible for nonzero a modulo five. Thus b=−a, d=2a and f(−2)=−2a. This proves the affine form. Conversely every nonzero affine slope gives the required pattern.

The leading field is proportional to t⁴ and the distinguishing change in the unnormalized field to t⁸. Exact identifiability therefore does not imply a usable noise margin.

## If the cyclic label order survives

An independent check uses the outer receivers x=±2 at y=1. A local shift or reversal of counter labels preserves the magnitudes of the two nonconjugate harmonics. Write P̂ₘ for their Fourier transforms of the return counts at this receiver. The leading field there is h₃ P̂₃. Compare the ratio of squared magnitudes between harmonics, which cancels common gain and h₃. For a target the squared leading harmonic magnitudes are (6±2√5)/4. The next relative term depends on h₄/h₃=−μt²/56+o(t²) and Re(P̂₃*P̂₄)/|P̂₃|². Integer arithmetic in the two coefficients of 1 and √5 tests the ratio and its next term. Of 621 normalized alternatives, 587 fail the leading ratio at one or both outer sites. All 34 remaining alternatives fail the next term. This ratio argument assumes both harmonics can be measured with a common gain and consistent assignment. The inner-site test above removes that assumption by using all five real readings.

## Finite observations

We tested a common known longitudinal profile exp[1−1/(1−(W/20)²)] cos(Ω W) on |W|<20 and zero elsewhere. Use W=0,8,32 and t=4,8,12,16,24,28,30,32. Each transverse cell in this numerical panel therefore stands for three physical receiver positions. The margin is the smallest peak component difference analyzed across alternatives. Two normalized histories can be made identical within error 10⁻⁶ per reading when the margin is at most 2×10⁻⁶.

For Ω=32 at the launch transverse cell alone the closest charged discrepancy is only 7.76×10⁻¹¹. With all four transverse cells it rises to 129.675 millionths for calibrated complex channels. With only the outer pair it is 2.205 millionths approximately. Discarding phases yields 2.109 millionths with either the four cells or the two outer cells. Excluding the W=32 plane reduces the four-cell magnitude margin to 0.105 millionths. Transverse access and longitudinal placement both matter.

For arbitrary label permutations, sorting the five real readings minimizes the largest component discrepancy under permutations. At the inner pair and unit gain the margins are 0.004804, 0.0003045, 0.00001548 and 0.000001148 as Ω runs through 4,8,16,32. At the highest carrier 360 of 621 normalized alternatives fall within threshold. Even the whole transverse panel of 25 cells has 32 such alternatives. Exact early-time identification survives, while this discrete finite-precision experiment fails.

An additional stress test allows independent positive scalar gains per site and sample, with the larger gain in either hypothesis at least .5 in launch-normalized units. Divide by that larger gain, fit the smaller ratio in [0,1] in both directions, and multiply the minimum discrepancy by .5. For sorted vectors u,v the optimum of maxⱼ|uⱼ−r vⱼ| is the least tolerance making all scalar intervals for r overlap [0,1]. The implementation compares every pair of interval endpoints, handling zero components directly. The inner-pair margins at Ω=16 and 32 are 7.698 and 0.574 millionths. This noisy experiment uses raw components, not near-zero normalization. Gains are common within each five-vector.

## Verification and scope

Subtracting f(0) reduces the family to 625 functions, four of them targets. Multiplying all labels by a unit transforms each target slope to one, permutes or conjugates the measured harmonic pairs, and maps the alternatives onto themselves. The calibrated complex test explicitly tries each relative additive offset. The magnitude and sorted tests are invariant to those offsets.

The numerical solver diagonalizes the 25-site charged transverse cell and uses a period-120 Fourier calculation in W with cutoff 60. Other periodic copies are causally outside the receivers' domain. The frequency tail and alias estimate uses six integrations by parts on the envelope, as in R348. Chebyshev interpolation across the cell eigenvalue changed by less than 3×10⁻¹⁴ when degree increased from 64 to 96. A second solver used five smaller Fourier blocks in y and direct causal Bessel integration in W on 30 selected rules. Their complex responses agreed to within 1.65×10⁻¹². A negative roundoff eigenvalue for the exact neutral zero mode initially produced invalid outputs in the sorting test. The solver now checks its magnitude before clipping to zero, and all reported scores use the corrected rerun. Numerical margins are not interval-certified.

Run sh replay.sh for exact integer checks and archived scoring. FULL=1 sh replay.sh additionally runs the numerical solvers with NumPy and SciPy. The exact and numerical claims apply to a specified family of laws with prepared transverse access. They do not derive charge labels, dimensions or a universal physical law from unrestricted data.

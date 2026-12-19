# R953 | Audit of the axial and oblique speed bounds

**The scalar determinant inequalities pass a separate check with analytic rounding enclosures.** I found no surviving counterexample to the axial conclusions of [R942](../../round942/front/report.md) or to the separable weighted-energy argument of [R949](../../round949/oblique/report.md). For the 125-layer production tour the sharp limiting speed for this linear energy estimate is .712768189824. The limit lets the cell shrink and keeps its word fixed. There is no strict support cone at positive spacing.

The principal numerical qualification in the two reports concerned floating-point rounding in the check of a continuum of scalar frequencies. I used integer coefficients near zero, forward propagation of two coordinate solutions with an explicit backward-error bound elsewhere, and a new minimum test between sample points. This checks all five cases, including the actual cuts of the two descendant blocks. No multidimensional finite-size eigensolver enters this certificate.

| Geometry | Lower limit | Upper limit |
|---|---:|---:|
| Fixed 125-layer tour | .712768189824 | .712768189824 |
| Fixed 502-layer palindrome | .713847405181 | .713847405181 |
| Fixed 1002-layer palindrome | .713308262256 | .713308262256 |
| Growing Hamiltonian substitution, fixed period | .712768189824 | .712769140942 |
| Growing rotor substitution, fixed period | .712768189824 | .712768428747 |

All entries are rounded. In the last two cases the figures bound liminf and limsup. The narrow interval does not establish a faster mode. The speed bound concerns energy variables, including arbitrary edge components. It gives no uniform nonlinear control, and it requires separation of the spatial coefficients by direction and label.

## Reproduction and input audit

Run `sh replay.sh` from this directory on the local CPU with the R408 Python environment and clang++. [words.py](words.py) imports R942's preparation to obtain candidate cuts, verifies the stiffness words, and checks the zero-frequency polynomial inequalities. A floating-point cut suggestion is harmless because the chosen inequalities subsequently have to pass. The inputs are the specified decimal speeds squared, equivalently b in {81,169,324,484,841}/400. This interprets the table entries as exact physical constants. [certify.cpp](certify.cpp) requires IEEE binary64, round-to-nearest and compilation without reassociation or fast math. [cross.py](cross.py) checks block occupation, label action, speed formulas and 18 positions independently using arbitrary-size integers.

There are 25 cyclic word classes in the 125-layer case. Only here is equivalence under cyclic shifts used. If one cut works, the periodic chain of any translate can use the same cut after relabeling its longitudinal coordinate. This argument is per label and applies after the scaled graph term has been bounded, not by independently translating labels of the coupled graph. All 125 columns are checked separately in each other case. The action identity for the translations verifies that every possible parent offset and label in a child block is represented. Each child block has uniform occupation in each half and its own parent once in the middle. The log (`log.txt`) records 525 tested columns, 9,961,353 endpoints and 1,012,920,724 transfer steps. Maximum bisection depth was 26. Exact checks (`cross.txt`) include the high-growth case described below.

## Between-node proof

At frequency x use R942's observations uⱼ and √rⱼ pⱼ, with r=1/b, from the two unit initial states. Stack the rows in a two-column matrix R. The Gram determinant D(x)=det(RᵀR) is the sum of squared two-row minors. In particular it increases on extending a prefix of the word. Its value D₀ at zero equals n Σ rⱼ. All arguments about D refer to the exact transfer polynomial.

The coefficient bound in R942 follows from the two shears. Each elementary update is I+xJeeᵀ with standard skew matrix J and e a coordinate vector times the square root of the observation weight. Propagating its extra δ kick gives R(x+δ)=R(x)+δ K R(x+δ), with strictly lower K assembled from the oriented minors of R(x). Thus ‖K‖≤‖K‖F=√D(x). Orthonormalize the two base columns by a common right factor. At order m in δ their exterior product then has norm at most (m+1)D(x)^(m/2). Squaring gives the bound binomial(m+3,3) D(x)^(m/2) for the order-m coefficient of D(x+δ)/D(x).

At zero D is even, by flipping the momentum sign. [words.py](words.py) calculates D₀ and the coefficients through x⁸ exactly by reversed transfer with denominators cleared. At the chosen dyadic endpoint e, e√D₀<.05. The terms of degree ten and above have sum in absolute value at most 400 D₀⁶ x¹⁰ for 0≤x≤e, from the coefficient bound and a geometric tail with ratio at most .05·14/11. The x² term exceeds all possible adverse contributions throughout this interval. This avoids subtracting nearly equal determinants at the origin.

For any closed remaining interval of width w, suppose D drops below D₀ but both endpoints pass. At the minimum xᵤ the first derivative vanishes. Take the nearer endpoint, at distance at most w/2. Write q=w√D₀/2. For q≤.111 the coefficient sum from degree two onward is bounded by 14q², by the series for (1−q)⁻⁴. Therefore this endpoint must have

    D(endpoint) ≤ D(xᵤ)(1+14q²) ≤ D₀(1+14q²).

The code instead requires two endpoint lower bounds exceeding an inflated D₀ times 1+15q²+10⁻¹², using q<.11. Otherwise it bisects. The strict slack covers rounding of the width, square root, comparisons and decimal D₀ readback. The dyadic endpoint at low frequency and the point 3 are represented exactly. Midpoints need only lie inside their intervals. This test uses the derivative only at a hypothetical minimum. No numerical derivative or Lipschitz constant is needed.

## Pointwise arithmetic enclosure

Here are details of the forward-error check, including the treatment of ill-conditioned and exponentially growing solutions. Let Xᵢ be the **unweighted** real two-component row for each successive observation u₀,p₀,u₁,p₁,… . Put X₋₁=(0,1), X₀=(1,0). The recurrence is

    Xᵢ₊₁ = Xᵢ₋₁ + aᵢ Xᵢ,     aᵢ = −x or x rⱼ alternately.

Use weights wᵢ=1 or rⱼ on the squares. Hats denote computed rows, interpreted as exact real numbers after each operation. Stop after any complete pair of rows if convenient. On that prefix define

    Lᵢⱼ = (−1)ʲ det(Xⱼ,Xᵢ), i>j,   zero elsewhere.
    W = diag(√wᵢ),    √D = ‖W L W‖F.

For fixed j the column L starts with 0 at j and 1 at j+1, then obeys the recurrence. For the computed rows let Eᵢ= X̂ᵢ₊₁−X̂ᵢ₋₁−aᵢ X̂ᵢ be the local residual, and dⱼ=(−1)ʲ det(X̂ⱼ,X̂ⱼ₊₁). Propagating each residual from its step gives exactly

    L̂ = L (diag(d) + F),    Fₗⱼ = (−1)ʲ det(X̂ⱼ,Eₗ) for l>j, zero otherwise.

An unused last diagonal entry of diag(d) can be one. This identity is useful because a growing fundamental solution need not have a small relative error in each component.

Let H=1+Σ‖X̂ᵢ‖². The following loose inequalities are sufficient.

* Since |aᵢ|≤15, at most four rounded multiplications/divisions and one addition per component give local error at most 10⁻¹⁴ times the sum of the two preceding row norms, plus 10⁻²⁹⁰ for underflow. Hence ‖E‖F≤3×10⁻¹⁴√H. All tested traces are finite and below 10⁶⁰.
* The adjacent determinant errors telescope from the exact initial pair. Thus max |dⱼ−1|≤√H ‖E‖F. The same upper bound holds for ‖F‖F by the elementary determinant inequality. Conjugation W⁻¹ F W costs at most √(max w/min w)<3.3. Consequently √D̂ ≤ √D (1+1.3×10⁻¹³ H). The program uses 5×10⁻¹³ times the computed unweighted sum plus two inside that multiplier.
* For the Gram of computed rows, let T be its trace. Straight binary64 summation of the products through at most 1002 iterations gives absolute errors below 2×10⁻¹³ T in each entry, with the weight rounding included. This follows by charging each term at most 1020 successive rounding factors, using Σ wᵢ|xᵢyᵢ|≤T/2 for the signed sum. The same relative budget holds for the sum of unweighted squares. Products and subtraction in the two-by-two determinant then cost less than 6×10⁻¹² times the square of the computed trace. The enclosure remains valid when the relative condition of the determinant is large.
* There is a second lower bound for the Gram of computed rows. The first two rows are exactly (1,0),(−x,1). Their weighted Gram has smallest eigenvalue at least r/(1+r(1+x²))≥1/(841/400+10). Adding rows preserves this lower bound. The largest eigenvalue is at least T/2. Thus .04 times the computed trace is a safe determinant lower bound. This fallback mattered on the 1002-layer word at label 82 near x=2.90625, where the direct subtraction enclosure was inconclusive. The integer check confirms enormous positive growth there.

The larger lower bound is divided by the square of the residual multiplier and reduced by another relative 10⁻¹³ for final arithmetic. Prefix monotonicity then supplies the endpoint lower bound for the whole word. This is an explicit rounding analysis with executable checks, not a machine-checked proof assistant development.

## Axial and oblique arguments

**Scaled graph and zero modes.** The axial perturbation h² M u/Ω would be unsafe to bound by h²/Ω alone. Equipartition gives (h/Ω)² mean(u* M u)≤1 on every positive-frequency eigenstate. Positivity then bounds the perturbation in RMS by h√‖M‖, including Ω≪h. For fixed blocks the transfer error and mean flux errors go to zero. At Ω=0 the normalized momentum is undefined. The actual graph has a single constant displacement null vector at zero Bloch phase, and acoustic slope means a directional limit. In the larger first-order energy space there are additional static edge modes, for which equipartition may fail.

R949 correctly handles those modes directly. When Ω→0 the velocity gradients vanish and only the **sum** of edge divergences has to vanish. Testing this sum against a bounded block primitive times velocity gives the corrected weight Hᵢ/√bᵢ in the current, where Hᵢ is the block harmonic mean stiffness. Gradients in all transverse directions fall on velocity by separability. Fixed-block Poincaré control replaces velocity by its block mean. The midpoint conjugation differentiates both generator blocks, giving the **sum** of the endpoint velocities. Its factor two cancels the bound ‖v‖·‖e‖≤1/2. An early R949 display had an extraneous half. I flagged it and verified the corrected display. The argument covers arbitrary static curl components and needs no gap near zero.

**Oblique transport.** At scaled frequencies away from zero the first-order residual implies equipartition up to o(1) and removes the O(h) internal block in operator norm. After transverse decomposition the longitudinal squared frequency s² can be negative or tiny. For s²≤δ²Ω², the longitudinal energy bound follows by summing the residual inner products, even for negative s². For s>3 the spectral gap to 4 max b=8.41 is uniform. All retained channels have s bounded away from zero for fixed δ. Their residuals are square-summable with total squared norm o(1). Comparing to a scalar transfer on each fixed block costs a constant times this norm in squared error. A fixed-depth superblock is needed for growing words before sending the depth to infinity. The constant can grow rapidly with depth. Within a superblock the exact comparison transfer has a single current, so averaging the child square roots is valid. No approximation has to propagate across the whole growing cell.

The weighted channel inequality bounds each current component by C√Eᵢ+o(1), with Σ Eᵢ→1. This avoids a spurious √3 in the Euclidean norm. Neither exact eigenstate selection at crossings nor spectral separation between branches is used. The fixed-word lower bound by the ordered 125th small-frequency branch is a secant argument in cell phase. The conversion to physical slope multiplies by the number of layers. Taking h→0 at fixed nonzero phase before sending the phase to zero matters, particularly in the two fixed palindromes. A transverse-constant axial solution supplies a lower test in three dimensions by taking arbitrarily broad finite transverse launches at each fixed time. Projection onto an exactly constant transverse mode on the infinite lattice would have infinite norm.

**Energy tail.** The approximate-eigenstate bound gives a uniform residual penalty by contradiction using bounded generators. A smooth long time cutoff followed by Plancherel controls the integral of the current in the unweighted evolution. One chooses the scaled window length T first, then a small positive dimensionless weight κ using a uniform O_T(κ²) remainder. Iteration is valid even if the tilted generator is highly nonnormal. The resulting K and κ can depend badly on speed slack, and there is no effective small-mesh threshold. In physical coordinates the exponent is −κ[R−(C+ε)t]/h since the conjugation uses lattice coordinates and the evolution uses t/h. On the infinite lattice the unbounded change of weight is justified first on finitely supported data by the banded series, then by density for half-space launches. The estimate bounds the norm in energy variables. Squaring gives energy fraction. It does not bound absolute displacement of the uniform zero mode.

I found no reason to extend the argument to the transverse ternary cube, time-dependent coefficients, a finite-step computer evolution, or nonlinear prepared clocks. Shortest-path tails at fixed h and the limiting exponential energy cone describe different limits.

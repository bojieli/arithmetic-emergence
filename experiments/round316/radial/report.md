# Two different loop rules give the same eight point measurements

We found two smooth, nonnegative, monotonically decreasing radial preparations with the same peak, zero initial velocity and equal initial quadratic energy. One obeys the desired loop rule. The other violates it. The largest envelope difference is below .000222 of the peak. Their eight point readings agree to 2.6×10⁻¹¹ in an independent spectral check. The same preparations are readily distinguishable if the last measurement is delayed by .1 model time unit.

The example concerns a continuum linear-response equation with precisely timed, local readings. It shows why the identifiable envelope family matters. A test of the rule that survives unknown gain, size and some shape variations can fail if the preparation admits sufficiently fine radial structure.

## What is being compared?

On a five-state label, a positive y step adds f(x mod 5) to the label while an x step leaves it unchanged. A unit loop shifts the label by f(x+1)−f(x) up to orientation. The target f=01234 gives a constant nonzero shift. The alternative 01034 does not. We prepare a grating on x,y multiples of five and label zero, with a common radial envelope F(r). Read that same label at the spatial origin at times 4,8,…,32.

In the smooth limit the cell Laplacian L=4I−adjacency diagonalizes the dynamics into radial modes of squared mass m²=αK₀λ with λ an eigenvalue of L. The common speed is c=√(α(1+K₀))≈1.09951. The weights of the modes at the origin are nonnegative, sum to one and have weighted mean squared mass 4αK₀. The detector measures the weighted mean of the mode values. Here α≈1.00000926927 and K₀≈.20890894205. This is a prediction for a specified transformation law and dimension.

## Why finite point samples are vulnerable

For each mode u the substitution v=r u gives the one-dimensional equation vₜₜ=c²vᵣᵣ−m²v with odd initial value rF(r) and zero initial velocity. Differentiating its one-dimensional Klein–Gordon solution at the origin gives, with G(r)=F(r)+rF′(r),

    u(0,t) = G(ct) − mt ∫₀¹ G(cts) J₁(mt√(1−s²))/√(1−s²) ds.

The first term has coefficient one for every mode. The integral kernel is bounded at s=1 because J₁(z)/z tends to 1/2. For a constant envelope one recovers cos(mt). In particular a shell at the wavefront affects the detector directly through the derivative of the envelope.

Consider any finite list of distinct positive sampling times. At rⱼ=ctⱼ add the smooth shell

    Bⱼ(r) = (ε/rⱼ) ψ((r−rⱼ)/ε),
    ψ(s) = s exp(1−1/(1−s²)) for |s|<1, zero outside.

Take ε sufficiently small for disjoint supports away from zero. The shell vanishes at its center, where rⱼBⱼ′(rⱼ)=1. It has zero effect at earlier times. At its own time its effect is 1+O(ε), and at later samples only the integral contributes O(ε). The finite matrix mapping shell coefficients to readings is lower triangular and tends to the identity. It is therefore invertible for all sufficiently small ε. Solving this matrix problem can reproduce any prescribed finite vector of readings, with bounded coefficients as ε shrinks. If the base envelope is strictly positive near the sampling radii, the perturbed profile stays nonnegative for small enough ε.

The perturbation has uniform size O(ε). Its first derivative stays bounded and its integrated squared gradient is O(ε) because the shells occupy thickness O(ε). Its second derivatives can grow as 1/ε. This argument imposes no a priori bandwidth bound. It does not guarantee monotonicity, equal total energy or practical invisibility at other times. Those properties must be checked separately.

## Explicit energy-matched example

Start from F₀=exp(−r²/(2·18²)) with a smooth taper from 38 to 50. For 38<r<b the taper is the logistic function of (b−38)[1/(r−38)−1/(b−r)]. Below 38 it equals one and above b it vanishes. The last causal radius is about 35.18. The positive rule uses this unchanged profile. The negative rule adds the eight shells of width parameter ε=.0625 with coefficients, rounded here,

    (−.000007108, −.00556924, .00369324, .04025005,
     −.10341396, .07863001, .10708174, −.34705537).

Use the full values in refined.json. The uncontaminated last readings differed by .32572 before adjustment. The fitted shell matrix has diagonal entries from .93854 to .99890. We vary only the alternative's outer taper endpoint to 49.99134505 to equalize energy outside the causal domain. We use the continuum quadratic energy per normalized cell for zero initial velocity,

    E[F] = 2π ∫ r² [c²(F′)²+4αK₀ F²] dr.

Both measured energies are 13522.18244 with relative discrepancy below 10⁻¹³. The energy of the profile difference divided by the original energy is 7.35×10⁻⁶. Its gradient contribution relative to the original gradient contribution is .001007. These are envelope norms, independent of the change in cell operator between the two runs. Matching this continuum energy has no implication for an exact nonlinear microscopic energy.

The shell gradient correction is bounded by .014808 against an original peak slope .033697. To check monotonicity, set y=s²/(1−s²). Then ψ′=exp(−y)(1−2y−2y²), with maximum 1 and minimum at y=(1+√7)/2. On each shell the minimum magnitude of the negative Gaussian slope is attained at an endpoint. The smallest margin after bounding the possible positive derivative correction is .001186. The taper outside all shells is monotonically decreasing. For the peak envelope change, score.py bounds each shell analytically and samples the taper with a derivative remainder. The taper derivative is bounded by 8/(b−38) because for v the larger of the two reciprocal fractional distances to an endpoint, (v²+4) exp(2−v)≤8.

## Checks and failures

The shell coefficients come from a 160-node Gauss rule per integration segment. A 280-node evaluation gives a maximum eight-sample mismatch of 6.3×10⁻¹⁵. The independent check expands rF in a sine series on [0,96], evolves each coefficient at frequency √(m²+c²k²) and evaluates the derivative at the origin. With 131,072 radial subdivisions it misses the 10⁻⁷ criterion at 1.21×10⁻⁷. With 262,144 and 524,288 it gives 1.98×10⁻¹⁰ and 2.58×10⁻¹¹. The spatial method is independent. It shares the cell operator with the front calculation.

The first four one-sided widths 1,.5,.25,.125 failed monotonicity. Several coarse spectral resolutions failed the tolerance. The narrower widths were selected after those failures. The alternative ε=.03125 profile is also monotone with perturbation energy fraction 3.37×10⁻⁶. Allowing opposite changes on both profiles gives a monotone pair at ε=.125. We retain the original calculations, failed energy bracket and refinement plan.

With the ε=.0625 profiles frozen, shifting t=32 to 32.1 produces an absolute difference .30978. Even .001 gives .00469. A time average over halfwidth .01 gives .01029 discrepancy and halfwidth .1 gives .32887. The two resolutions of the shifted tests agree within 1.1×10⁻⁶. These are tests of this pair, and a different pair could be designed for another finite sampling schedule. The construction does not establish indistinguishability for averages, noisy clocks, entire histories, or finite-resolution dynamics.

Run sh replay.sh to score the saved calculations. FULL=1 sh replay.sh requires NumPy and SciPy and regenerates them. All scripts use local CPU memory.

# Spectral bounds, alternatives and local counts

## Exact graph endpoint

Write κ=.20890894205034952, B=1+κ, k=κ/n². For each unitary step U let V=U⁵, T=2−V−V*, and F(V)=Σ wⱼVʲ, j=−3,…,3, using the Lagrange weights at 1/5. Denote the one-axis operator by

    Y_i = B G(T) + k(2−U F(V)*−F(V)U*),     G(t)=t+t²/12+t³/90.

Expansion with exact rationals, verified in study.py, gives

    |F(V)|²=1−q(T)
    q(t)=924 t⁴/1953125 + 14784 t⁵/244140625 + 60984 t⁶/6103515625.

On [0,4], 0≤q(t)≤q(4)<.23 and 0≤q′(t)<.261. The spectral theorem for each separate U bounds its stiffness below by zero and above by

    B G(t) + k(2+2√(1−q(t))).

Its derivative is at least B−κ(.261)/√.77>1. At t=4 and U=−1 the upper bound is attained since F(−1)=.8808832. Equality requires U=−1. Zero requires T=0 and U=1. Individual bounds can be added regardless of the X,Y commutator. The neutral character permits all U=−1 simultaneously, giving Ymax=D y(π,n), with

    y(p,n)=B G(2−2cos(5p)) + k [2−2Σ wⱼ cos((1−5j)p)].

All intermediate values occur on the continuous neutral diagonal by continuity from p=0 to π. The endpoint occurs exactly on periods divisible by ten. The continuous interval is the correct test for stability uniformly as boxes increase. An open instability interval occurs on sufficiently large admissible tori. The constant mode gives free drift and is excluded from strict oscillation criteria.

## Stability interval

Use the [R316 constants](../../round316/stencil/stencil.py) b=bₜ, a=2bₜ²−cₜ and P_h(x)=x−b x²+a x³−h x⁴. The half trace at λ=P_h(x) is

    z(λ)=1−λ(.02)(m−2−u)[2m−(m+2)u+u²],    u=λ/25
    m=2+η+1/η,   η=1+.04[.2 log(84.79318771573914)−.8].

The derivative with respect to u is −(m−2u)(m−2−mu+u²), negative through u=14.6/25. The first z=−1 is at λ*=14.582614312. Negative λ gives z>1. Because the neutral spectrum fills the interval from zero, a disconnected higher stability region cannot help.

For strict positive-mode stability in the continuum of spatial phases for every n, require 0<P_h(x)<λ* for 0<x≤X=D y(π,1). Write P₀ for the cubic. The upper constraint on h is P₀(X)/X⁴ since P₀(x)/x⁴ decreases on the stated domain. For D≥3 the lower constraint is max (P₀(x)−λ*)/x⁴ over x>0 up to X. The derivative has sign given by 4λ*−3x+2bx²−a x³, which decreases on [0,41] and changes sign near 20.35. Thus the maximum is attained at the same interior point for D=3,4,5. Equivalently solve P_h′(r)=0 and P_h(r)=λ*. Numerical bisection gives the strict intervals in units of 10⁻⁵

    D=3       2.579540015 < 10⁵ h < 6.439709843
    D=4       2.579540015 < 10⁵ h < 2.643172893
    D=5       2.579540015 < 10⁵ h < 1.316502909     (empty).

For higher D the neutral interval contains the D=5 interval. For D=2 at the proposed coefficient P_h′>0 up to X, with P_h(X)<λ*. A zero at a stability boundary is excluded because it may induce secular growth. These tests use continuous phases. A finite torus need not hit isolated marginal modes.

## Increasing control

Let H=33. Write the derivative of an alternative polynomial in the degree-r Bernstein basis on x/H. To match P_h through x⁴, set the first four basis coefficients to

    u_j=1−2bH j/r + 3aH² C(j,2)/C(r,2) −4hH³ C(j,3)/C(r,3).

Here C means a binomial coefficient, zero if the top integer is smaller. Set every remaining coefficient to .01. Integrate from zero. The first degree r≥3 satisfying the protocol's positivity and endpoint criteria is r=8. This gives a degree-nine polynomial with positive derivative throughout [0,H] since the basis is nonnegative and sums to one. The integrated endpoint H Σu_j/(r+1)=13.875940374 is below λ*. All D≤4 spectra fit inside this interval. This construction is local in the sense of finite graph range. It changes the signed couplings and is not a proof of a matching nonlinear interaction. The degree is minimal only in this particular tested construction.

## Edge-weight proof and measurement

In the neutral sector the spatial delta has equal spectral weight on every plane wave. Its normalized spectral measure is the pushforward of uniform momentum by θ(p)=acos z(P_h(Σ y(pᵢ,n))). The cumulative weight of the last δ radians can in principle be reconstructed from all local cosine moments, i.e. the diagonal entries of Chebyshev polynomials of the half trace. Such moments are accessible for the free stroboscopic recurrence prepared symmetrically or by combining the forward and backward returns with a common initial displacement. This calculation evaluates the exact measure directly. No finite-record noisy inversion was performed.

For D=3 at the specified h, the turn r=17.692853286 lies strictly within the band. It is a regular value of Σ y. Indeed the correction to the derivative of B G(2−2cos(5p)) has magnitude ≤2κΣ |wⱼ||1−5j|<1.266. Any critical p therefore obeys |sin(5p)|<.105, so t<.012 or t>3.988. If any axis is at a low critical point, the sum at a full critical point is bounded by 2(8.094)+B G(.012)+4κ<17.04. If all three are high it exceeds 3B G(3.988)>21. The level set is a compact regular surface with finite positive density by the coarea formula. Since P_h″(r)<0 and z′<0 at the corresponding λ, angular deficit is quadratic in Y−r. The weight is asymptotically a positive constant times δ^(1/2).

For a strictly increasing law up to the endpoint, each one-axis maximum at π is isolated and quadratic. The strictly increasing upper envelope above has a deficit at least proportional to 4−t, which is quadratic in p−π. Smoothness provides the reverse bound. With nonzero derivative of the angular map this gives weight proportional to δ^(D/2). These exponents take infinite spatial volume before shrinking the window at fixed n. They are not long-time pointwise decay estimates.

The script edges.py counts all momenta of period 2N per axis. It converts each angular window to an interval of Y by bisection. For the interior surface it sorts the two-axis sums and counts admissible pairs for every third momentum. For isolated maxima it first discards single-axis deficits larger than the total allowed, then counts sums of remaining nonnegative deficits. This avoids constructing a D-dimensional mesh. Shell windows are (160,40,10)×10⁻⁶ radians, the others (16,4,1)×10⁻⁶. The listed slopes are log ratios on adjacent windows divided by log 4. Running `sh replay.sh` requires Python 3 and shasum.

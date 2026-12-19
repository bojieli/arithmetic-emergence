# R894 | Does slow forcing erase the clock discrepancy?

**Slow forcing suppresses work on a localized quartic receiver. Recovery of its phase requires additional dynamical control.** The exact radial equations give a conditional phase estimate independent of the zeros in R885. Two auxiliary response equations show how it can fail. In the actual isolated receiver tests the charged tail accounts for most of the second spatial moment in two of three states, even though its energy fraction is small. Neither permanent memory nor its absence has been established for these states.

## Bound after removing the common time change

Take the R885 radial incident field of factor A(t/L)=1+ε[S(t/L)−S(t/L−2)], where S is clamped quintic smoothstep, ε=±.0031655, L=60s and pulse width 3L. Use wave-speed-one units. The exact transformation T±R=h(t±r), h′=A, Rχ=rF maps the free spherical pulse to vacuum. At the center F(t,0)=h′(t)χ(h(t),0), so after passage the common age change 2εL has already been removed when comparing χ to isolation at time T. This treatment concerns the radial continuum and does not incorporate directional propagation or discretization errors.

[Derivation and hypotheses](theory.md) give the graph force coefficient κ in this frame and bounds valid at every radius and either sign,

    |κ−1| ≤ min(.012743, .012566 R²/L²),
    |∂Tκ| ≤ min(.024351/L, .131067 R²/L³).

For the actual nonnegative graph potential V, the work rate is exactly ∫κ_T V d³R on full space. Over CL time the ordinary energy change, including the difference between the two energy definitions, is bounded by

    (.012566 + .131067 C) sup_T ∫ R² V d³R / L².

This is a small-size result when the second moment relative to energy scales as the squared receiver radius. It applies to every intermediate time from isolated initial conditions. An action or energy determining the carrier frequency with bounded derivative and comparable control of any direct phase term then gives O(1/L) phase discrepancy for a fixed receiver. Uniform control of a moment of order α>1 suffices with rate O(L^(1−α)). The same estimate works with a time-averaged moment for the integrated work and an endpoint moment for the instantaneous energy conversion. An alternative first-order result in [theory.md](theory.md) requires a stable enough tangent propagator into the clock readout. A position-dependent frequency gap by itself gives no such estimate.

The constants for the readout and the frequency map must remain bounded in the limit taken. Shrinking a receiver by dilation can change its intrinsic frequency. Fixed-radius slow forcing and shrinking at fixed intrinsic response are distinct limits. The phase estimates concern an observation interval of order L. Even small residual rates can accumulate over much longer intervals.

## Two obstructions using the exact coefficient

Write x=T/L, ρ=R/L, H′=A, H(0)=0, G=H⁻¹ and w=G′. Uniform Taylor expansion of the numerator and denominator in theory.md gives

    κ−1 = (2/3)ρ² D(x) + O(ρ³),
    D = w″/w − (3/2)(w′/w)².

Here D is the Schwarzian derivative of G. The remainder follows from the Lipschitz second derivative of w. Set b=3+2ε. The force is supported in −R≤T≤Lb+R, symmetric about Lb/2 because A is symmetric about 3/2. The integral of D equals −J/2, where

    J = ∫(w′/w)² dx = ∫₀³ A′(y)²/A(y)³ dy > 0.

This follows by integrating (w′/w)′ and changing variables x=H(y).

1. A neutral coordinate q starting at rest at zero with q″(T)=1−κ(T,R) has terminal velocity tending to zero and finite displacement. Indeed Lq′→R²J/3 and q=(Lb/2+R)q′→bR²J/6 at the last edge by symmetry. Its kinetic energy is O(L⁻²). This displacement is second order in amplitude. The linearized coefficient has zero time integral because the endpoints and interval mean of the linear perturbation to w have the same integral, and its first moment also cancels by symmetry. At R=1, ε negative, direct quadrature (`check.txt`) gives q=1.43881×10⁻⁵ at L=256 versus limit 1.43527×10⁻⁵. The positive sign gives 1.43122×10⁻⁵ versus 1.42772×10⁻⁵.
2. A soft oscillator q″+(λ/L)²q=1−κ has terminal limit −(2R²/3)∫₀ᵇ D(x)sin(λ(b−x))/λ dx by the retarded solution. This can survive at first order in ε. At L=128 and R=1, ε negative, the exact coefficient gives .00348506 for λ=1 and −.00052556 for λ=3. In contrast, with fixed frequency .5 the value is −.000000846 and the absolute force integral bounds the response by O(1/L). Soft-mode checks (`soft.txt`) compare direct and leading-order forcing at the same finite endpoint.

These examples disprove inference from the small coefficient or small terminal energy alone. They use auxiliary forcing channels. An actual graph perturbation has a specified projection of the graph force into each mode, which can vanish by symmetry or conservation. The soft family changes the oscillator with L and illustrates a lack of uniformity near a continuous spectrum. No coupling strength to such modes is inferred here.

## Does the isolated graph satisfy the moment hypothesis?

I evolved the unforced R858 folded 125-site profiles with the original cubic acceleration out to 8640, measuring V with multiplicities, every 90 time units. Moments omit the common 4π angular factor. The active radius grows at 1.16 per unit time from 220. Initial charged profiles are tapered at radius 96/c and the mean field is removed as in R858. At h=2, dt=.125 the final samples were

| state | M₀ | M₂ | fraction of M₀ outside 160 | fraction of M₂ outside 160 | fraction of M₀ beyond .1T |
|---|---:|---:|---:|---:|---:|
| W | .43325 | 476.0 | .00770% | 3.85% | .00124% |
| M | .69595 | 792.0 | .01883% | 60.62% | .01404% |
| P | .71005 | 1319.2 | .03591% | 74.93% | .02762% |

At h=4 with dt=.125 and .0625 the exterior M₂ fractions are 3.84–3.92%, 61.08–61.13%, and 74.48–74.60%. The time series summary (`moments.txt`) shows the M core M₂ mean holding near 314 and P near 305 over the last three 2160-unit intervals. Meanwhile exterior M₂/T² in units 10⁻⁶ rises from 4.38 to 6.01 for M and 8.38 to 12.25 for P. W falls from .36 to .26. This finite window does not decide whether the tail persists. At L=1920 using the sampled isolated moments through 6300 as a proxy, the integrated derivative estimate divided by initial M₀ is .000116 W, .0000567 M, .0000639 P. These are sensitivity estimates. A certificate for a driven solution requires its own moments and continuous-time control.

A persistent potential amount δ beyond vT implies M₂≥δv²T². Splitting at radius 160 gives a complementary work-rate bound .131067·160² M₀,core/L³ + .024351 M₀,exterior/L. A small constant exterior fraction alone therefore leaves a constant work allowance on CL windows. That allowance need not be realized, and work on outgoing radiation need not return to the central clock. A local proof should track incoming energy flux through the core boundary and the transfer of perturbations into measured phase. Simply discarding the exterior in the whole-space identity loses the boundary term.

## Reproduction

Run `bash replay.sh` here for quadrature and cached profile diagnostics. Run `bash replay.sh full` to regenerate the nine radial traces with clang++ and the project R408 Python environment. Source files import R858 initial conditions, the folding symmetry and radial stencil. The sampled inequalities in check.py are implementation checks. The estimates follow analytically from theory.md.

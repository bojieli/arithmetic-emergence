# Can two clocks and two waves share one geometry?

**Result.** A variable wave speed and a varying clock rate alone cannot identify universal coupling. Allowing an unknown spatial scale lets a single pair fit identically. A second independently coupled wave or clock makes the claim falsifiable. In a fixed-rod test with a static, spatially varying lapse, clock readings predict the matched pulse's travel time within 0.00144 on the finest grid. A second wave sharing the same flat-region calibration misses this prediction by 0.20006. All signals here are simulated.

## What is necessary and sufficient?

Restrict to a common static chart, synchronized time t, no shift, and one spatial coordinate x. A candidate line element is

    ds² = −c₀² N(x)² dt² + A(x)² dx²,     N,A > 0.

Set N(0)=A(0)=1 by reference calibration. Write Rᵢ(x) for each stationary ideal clock's frequency relative to its own reference. Require all wave species to have the same independently measured reference speed c₀. Let vⱼ(x)>0 be local coordinate characteristic speeds, equal in both directions. Under the stated restrictions a single metric reproduces these clock rates and ray speeds if and only if

    Rᵢ(x) = N(x) for all i,     vⱼ(x)/c₀ = N(x)/A(x) for all j.

Necessity follows by taking dx = 0 or ds² = 0. Conversely, if each family agrees internally, set N equal to the common R and A = c₀R/v. Independent rods remove this freedom. For A=1 the prediction is vⱼ/c₀ = Rᵢ. With unknown rods one wave and one clock always fit. Two waves with distinct speeds at the same event or two normalized clocks with distinct rates cannot both fit, whatever A is chosen. This criterion concerns local rays and stationary clocks, not a proof of universal matter dynamics or gravity.

For a wave W uₜₜ = ∂ₓ(K uₓ), with positive static W,K, the characteristic speed is √(K/W). For a minimally coupled massless scalar in this 1+1 metric the coefficients are proportional by the same constant to A/(c₀N) and c₀N/A respectively, directly by inserting the metric into the divergence-form scalar action. Thus WK must be spatially constant for this stronger identification, with fixed field normalization. A varying common multiplier preserves the cone but can change amplitudes and reflections. The simulated models deliberately take W=1/v, K=v. The coordinate ξ(x)=∫₀ˣ dx′/v(x′) then reduces the PDE exactly to uₜₜ=u_ξξ. This gives an independent analytic timing check without a short-wavelength assumption.

## Controlled experiment

In the free class-two model, fields constant along y and the central coordinate see only the X shifts. The original constant-background long-wave speed in this sector is c₀=1/2. The following variable coefficients, stationary clock species and fixed rods are additional hypotheses. No third spatial direction or full Lorentzian symbol is inferred from a one-dimensional sector.

Let B(x)=sin⁴(π(x−1/4)) on 1/4<x<5/4 and zero elsewhere. Set N=1−0.36B, A=1. Three stationary harmonic oscillators satisfy q̈+(2π f R)²q=0, starting at rest with unit displacement. Their (f,R) pairs are (3,N), (5,N), (5,N(1+0.22B)). In metric coupling, rewriting a fixed local oscillator frequency in stationary proper time gives R=N. The third clock explicitly violates that assumption. The shared reference region cannot distinguish the couplings.

Integrate the clocks for four coordinate units by centered differences. Estimate their frequencies from first and last upward zero crossings, with linear interpolation. Divide by each reference reading. Use the first clock alone on the grid to predict the six travel times by trapezoidal integration of 2/R. No wave arrival is used to adjust this prediction. Test the other two clocks and three pulse equations against it.

Launch a compact right-moving displacement cos⁸(πx/0.4) on |x|<0.2 and zero elsewhere. A previous frame translated left by c₀Δt initializes it in the reference region. Propagate with centered time differences and midpoint fluxes on [−1,2.5], zero endpoints, Δt=0.75h. The maximum speed is 0.5 and the update is stable by the weighted energy bound Δt² max(1/W)max(K)/h²<1. Detect peak arrival by a quadratic fit to the three samples around the maximum through t≈4.1. Receivers are at x=0.25,0.50,…,1.50. No reflected continuum pulse reaches these receivers in the observation window. These times concern resolved packet peaks, not infinitesimal discrete support.

| Wave speed | Continuum arrival at 1.5 | Simulated, h=1/400 | Max deviation from clock prediction over six sites |
|---|---:|---:|---:|
| c₀N | 3.371708 | 3.373176 | 0.0014345 |
| c₀√N | 3.170715 | 3.171833 | 0.2000603 |
| c₀ | 3.000000 | 3.000912 | 0.3709820 |

The clock prediction at x=1.5 is 3.371742. At x=0.75 the normalized rates of the first two clocks are 0.639980 and 0.639945, converging to 0.64. The third reads 0.780756, approaching 0.7808. Its relative discrepancy of 22% compared with either ideal metric clock is independent of spatial calibration. The second pulse is 25% faster than the first locally at the center. It could fit the first clock alone by taking A=√N, but that choice would spoil the first pulse.

## Robustness and limits

The matched wave's maximum absolute error against continuum quadrature at h=1/100, 1/200, 1/400 was 0.022787, 0.005877, 0.001468. The largest fine-grid clock error was below 0.000055. Simpson grids of 2,048 and 4,096 intervals agreed within 10⁻¹⁰. Repeated grid refinement separates the large coupling violations from discretization. Finite receiver sets alone cannot prove pointwise agreement between sites. No timing noise, backreaction, moving clocks, simultaneous time variation or coordinate reconstruction is tested. The matched model intentionally encodes a metric. Its success checks consistency and recoverability. The controls demonstrate that the clocks and waves can disagree even with the same graph and reference calibration.

Run `python3 run.py` in this directory with Python 3.9+ and the standard library. `results.json` contains all grid-level observations, predictions and residuals. Clock channels are ordered as specified above.

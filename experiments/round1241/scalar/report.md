# Vacuum dilation and a physical two-mode rate change

**Both frequencies scale exactly by ρ for dilation-related classical solutions.** In three space dimensions this follows the fixed-action branch whenever the actions uniquely identify that state. Fixing total energy selects a different comparison. Two revised stationary profiles have frequency sensitivities 1.129 and 1.223 at fixed energy instead of 1 at fixed charge. In the original theory, an incoming scalar wave can change the vacuum seen by an *already running* two-mode clock. The plateau rate passes a 500 ppm test for both signs and both onset durations, yet the onset still affects the result.

## Which quantities stay fixed

Let X approach a unit constant vacuum, with smooth field equation X_tt−BΔX+∇V(X)=0, constant B>0 and V homogeneous quartic. The precise shape of the graph potential is immaterial here. For ρ>0 set

    Xρ(t,x) = ρ X(ρt,ρx),       Pρ(t,x) = ρ² P(ρt,ρx).

Every term in the field equation acquires ρ³. A central linear projection, with any known vacuum contribution removed, acquires a positive amplitude multiplier ρ and the original phase at ρt. Any pair of genuine frequencies transforms together. An irregular phase history transforms as a whole and need not have a constant frequency. A fixed laboratory aperture is not mapped into itself. This argument uses the smooth theory without finite lattice scales, traps, imposed walls or unscaled frequencies in a bond correction.

In d dimensions total rest energy scales as ρ^(4−d). The symplectic potential ∫〈P,δX〉dᵈx pulled back at fixed ρ acquires ρ^(3−d), as do internal rotation charges and canonical action integrals. Thus the map is symplectic at a fixed time precisely for d=3. There Eρ=ρE, radii shrink by 1/ρ and any scalar Coulomb coefficient in ρ−C/r stays fixed. For an exactly periodic finite-energy state satisfying [R670](../../round670/boundary/report.md)'s decay and virial hypotheses the scalar charge is Q=4πBC=E/ρ. This surface flux is different from an internal rotation charge J. It does not independently constrain the frequencies.

Suppose a regular family of bound tori has a complete set of actions I, fixed discrete branch labels and angular frequencies ω. Then

    E(ρ,I)=ρ e(I),       ω=ρ ∇e,
    dE=E d ln ρ + ω·dI,
    dω=ω d ln ρ + ρ Hess(e) dI.

Dilation maps an individual torus even without a family. The derivatives comparing neighbors require a differentiable family, a differentiable Hamiltonian and finite action integrals. A single exact charge is insufficient to identify two actions. At fixed energy only ω·dI/d ln ρ=−E is imposed. With two actions the remaining transverse variation can change both frequencies. For a single rotating branch with dE/dJ=ω (stationarity of E−ωJ at fixed boundary), the fixed-energy slope is

    (∂ ln ω / ∂ ln ρ) at E = 1 − E / [ω² (∂J/∂ω) at ρ].

This expression presumes a regular invertible branch. Holding E and J simultaneously generally disallows a neighboring solution at changed vacuum. For a multiple-mode generalization, keeping an action ratio fixed as well as E would select one direction dI/d ln ρ=−EI/(ω·I) when that denominator is nonzero. Equal profile norms at launch do not imply conservation of such a ratio.

The original interaction only enforces discrete counter selection. There is no demonstrated pair of conserved rotating charges for [R1240](../../round1240/ground/protocol.md)'s ordinary and central oscillations. The homogeneous dilation prediction is exact for their jointly rescaled *initial data* irrespective of binding. Exact unit sensitivities for a slowly changed physical state need additional dynamical control of actions, mode conversion and radiation. The massless continuum precludes assuming a uniform spectral gap. In particular, a global energy constraint on the clock plus incoming scalar field does not imply a fixed energy for the local core.

## Stationary check in a model with a true charge

[branch.py](branch.py) independently solves the radial equations of the **revised** [R406 interaction](../../round406/lift/report.md), B=1, with pattern-two charge J=ω∫〈u²〉. Seed the boundary solve with a saved profile. Integrate J and E as two additional radial unknowns, impose Y′+(Y−ρ)/R=0 and u(R)=0 at R=240, and add Q²/(8πR) exterior energy. Solve separately with either prescribed J or prescribed E and with unknown frequency at ρ=1±.002 and 1±.001. The finite outer radius is common to all solves. The omitted massive tail terms are small for these states. There is no claim of rigorous branch existence or stability.

| Baseline ω | E | J | Fixed J slope | Fixed E slope, ±.001 | From dJ/dω |
|---:|---:|---:|---:|---:|---:|
| .394591845 | 15.70235 | 38.39578 | 1.000000 | 1.128687 | 1.128686 |
| .385336404 | 18.07553 | 44.47707 | 1.000000 | 1.223251 | 1.223249 |

At ρ=1 the flux and energy agree to 6×10⁻⁹ absolute. Symmetric frequency variations ±.0001 give dE/dJ within 1.4×10⁻⁷ of the baseline ω. At fixed E the charge decreases with increasing ρ. Logs (`branch.txt`) report both difference scales. The rows describe two separate single-frequency equilibria. They provide a quantitative counterexample to identifying fixed energy with fixed internal state.

## Changing the environment after launch

[R499](../../round499/metric/report.md) gives a conformal construction of specially prepared clock histories and [R501](../../round501/rolling/report.md) shows that the initial phase profile matters for rolling vacua. Here the intervention is entirely exterior to the original clock at launch. The [frozen protocol](protocol.md) and hashes (`freeze.sha256`) use the original R1240 two-mode profile in the [R1242 solver](../../round1242/binding/radial.cpp), B=.95 and 25 internal fields. It is a weak-binding candidate evolved with the full original nonlinear equations.

For c=√B, let S be the unit quintic smooth step, d=24 or 96, and I the primitive of S((t−112)/d) vanishing at early times. Introduce the free spherical neutral contrast

    δm(t,r) = bc [ I(t+r/c)−I(t−r/c) ] / (2r),       b=±.02.

The quantity rδm solves the 1D wave equation with odd continuation. The central value is b S((t−112)/d). Add its field and time derivative at t=0 only. All labels are untouched inside r=112c≈109.16. No driving acts afterward. At sufficiently late times in the interior the empty solution is uniformly shifted by b. This is a local plateau, not a global change of an infinite vacuum by a localized operation. Continued to infinity the displayed data approach b/2 in contrast at fixed time. One can taper them beyond the causal region of the experiment. The simulated boundary is beyond cT+85 at T=520. In the interacting solution the incident vacuum excludes the clock's own field. The empty runs check this imposed reference. They cannot measure the interacting self-field split exactly.

The central angular phase is minus the unwrapped argument of the conjugate mode projection, sampled at the first radial site. Invert each mixed rest phase by monotone cubic interpolation to obtain ages. Compare every endpoint pair of predicted duration ≥32 on t=280–460 with (1+b)Δt. Use one rest reference per mesh, with no profile readjustment. The incoming wave is fully contained in the initial data and the central rate is predicted before inspecting either clock. The conclusion is conditional on calibration, known incident wave, radial symmetry and a fixed center.

## Results and limits

Peak errors below include both individual and pair errors relative to the predicted plateau rate. The signed long errors use the full interval 280–460. The last columns are errors in cumulative ages at 460 relative to 460+bI(460).

| Onset d | b | Peak ppm h=1 | h=.5 | h=.25 | Long ppm fine, ordinary / central | Age errors fine |
|---:|---:|---:|---:|---:|---:|---:|
| 96 | +.02 | 275.98 | 275.70 | 275.71 | +25.41 / +35.01 | +.0254 / +.0204 |
| 96 | −.02 | 295.47 | 295.66 | 295.47 | −20.22 / −17.42 | −.0210 / −.0165 |
| 24 | +.02 | 353.74 | 345.50 | 343.71 | −86.76 / −54.12 | +.0046 / +.0018 |
| 24 | −.02 | 308.02 | 304.95 | 303.89 | +92.98 / +74.52 | −.0035 / +.0004 |

No violation over 529,266 overlapping endpoint pairs in the 12 shell tests. Projection amplitudes stayed above .423 of launch with phase increments .120–.316 radians. Through time 520 the radius-24 nonneutral energy relative to launch reached .52039 and relative to current reached .51984. The 50% criterion passes narrowly. The 80% criterion fails. The benchmark of 500 ppm concerns whole rates. The worst 354 ppm corresponds to about 1.8% of the imposed 2% signal.

The primary data (`scores.csv`) use .5 cadence and dt=h/4. With h=.25 the empty plateau differed from the predicted field by at most .0016 ppm. During the faster rise the local field deviation reached 23.3 ppm. As a post-test check, changing the output cadence to .125 reduced the peak error of the constant-vacuum matched dilation control from 29.69 to 3.57 ppm, while the fast positive shell still gave 343.56 ppm. Finer cadence results (`fine.txt`) confirm persistent sensitivity to the onset. Plateau rates are close to the dilation law. They do not satisfy it exactly after this preparation. Establishing an adiabatic limit would require increasing the ramp duration while controlling changes in the underlying mixed state over longer times. Two ramps cannot settle that limit.

Run sh replay.sh from this directory to verify frozen inputs and rescore archived records. This passed locally. Add the argument full to recompute the nonlinear shell runs, the output cadence check and the constrained stationary branch comparisons with Python, NumPy, SciPy and clang++. [shell.py](shell.py) incorporates the incoming wave and reads the original mixed data. [score.py](score.py) computes the primary tests, and [cadence.py](cadence.py) repeats them on [refined output](refine.py).

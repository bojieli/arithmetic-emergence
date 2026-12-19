# Weakly bound matter and a long-range scalar field

**In the two through five dimensional models tested here, only three dimensions allow a unit-action radial ground state at arbitrarily weak coupling with a nonzero scalar flux at infinity.** Two dimensions allow weak binding but screen the static flux. Four and five dimensions require sufficient coupling for binding. Strong coupling can produce persistent concentrations in all four dimensions.

This result depends on the radial equations, the allowed couplings and what counts as viable matter. A nonzero limiting flux is a physical criterion we chose. It is not a requirement imposed by the arithmetic. The study gives a conditional way to distinguish dimensions. It does not explain why the universe must choose these equations or that criterion.

## The distinction is analytic

Let ψ be the matter amplitude, φ the scalar field, and g>0 their coupling. Write J=r²(r/L)^(D−3) and Δ_J f=(J f′)′/J. Normalize the radial action ∫J|ψ|² dr to one, omitting the angular area. The extension of the [three-dimensional formation calculation](../../round346/matter/README.md) is

    i ψ_t = −Δ_J ψ − g φ ψ,
    φ_tt = Δ_J φ + g|ψ|² − φ⁵.

The kinetic and field energies are nonnegative. Their competition with the attractive term −g∫Jφ|ψ|²dr determines whether a state can have lower energy than dispersed matter. At fixed finite L the [proof](theorem.md) establishes the following results for this continuum model.

* In D=2 and D=3, sufficiently broad trial profiles achieve negative energy for every g>0. Minimization gives a radial ground state. The whole minimizing set is stable against fixed-action radial perturbations provided the flow exists globally and conserves action and energy.
* For a stationary profile define F=−Jφ′. In D=2 any nonzero limiting F would require infinite field energy. The integrated nonlinear response exactly screens the source. In D=3 the limiting flux is strictly positive and the scalar potential falls as 1/r. In fact F(∞)/g≥1−5g⁸/96. At g=1 at least 94.79% of the static charge survives. At weak coupling the absolute flux shrinks while its fraction tends to one. The inverse square root of the kinetic energy grows proportionally to g⁻².
* In D=4, g²L≤4 precludes binding. In D=5 a different bound excludes binding below a positive threshold, including g=1,L≤4.0440. These are sufficient exclusions. The exact thresholds remain unknown. For g=1 and L=32 or 78, explicit negative-energy trial profiles prove the existence of radial ground states in both dimensions.

A stationary scalar tail is different from scalar radiation at a nonzero frequency. Cancellation of a breathing mode as in [R352](../../round352/lifetime/report.md) can coexist with a nonzero static field.

## Existence and formation are different questions

For the numerical tests, two separated shells start from an empty center without a prepared scalar field. Their energy is positive. The proof of stability of ground states does not decide whether these shells will reach a bound state.

Use the same radial probability as in R346. The two initial supports are [30,126] and [132,288]. On each |r−d|<w/2 let

    √J ψ = √[4/(3w)] cos²(π(r−d)/w) exp(−i α r²/4).

The pairs (d,w) are (78,96) and (210,156). Each carries half the action. The common inverse chirp α=1/3200 is the main case. Staggering the outer chirp to 1/4800 while increasing the inner one preserves the continuum energy at the same D. The scalar and its initial velocity vanish. The concentration statistic m₅₀ is the fraction of total action inside radius 50. Initially m₂₅=0 and m₅₀≈.00832. Measurements are eight time units apart.

The shell geometry, radial probabilities, velocity profile, scalar speed and g=1 are shared across dimensions. The radial kinetic operator changes. For u=√J ψ it contains (D−1)(D−3)/(4r²), giving slightly different initial energies from .00158 to .00181. We compare within each D against g=0.

### Default radial measure

For L=1 the volume element is r^(D−1)dr. With common chirp the sampled m₅₀ intervals from 4800 to 6400 were

* D=2 gave .626–.690, versus .078–.190 free.
* D=3 gave .354–.450, versus .023–.071 free.
* D=4 gave .00555–.0221, versus .00533–.0206 free.
* D=5 gave .000990–.00489, versus .000990–.00489 free.

In D=4 and D=5 the initial m₅₀ peaks reached .225 and .183. A peak alone would have overstated formation. Staggered shells also gave small late m₅₀ in D=4 and D=5, below .025 and .0055 respectively.

### Matching the area at the inner shell

At L=78 a given unscreened enclosed charge gives the same static field gradient at r=78 in every D. This changes the physical strength of the interaction. If both fields are multiplied by √C with C=L^(3−D) to restore ordinary volume r^(D−1)dr, the effective coupling is g/√C and the effective fifth-power coefficient is 1/C². The two panels are different physical comparisons.

With common chirp the late m₅₀ ranges at L=78 were .176–.432 in D=2, unchanged in D=3, .692–.755 in D=4 and approximately .434–.436 in D=5 on the stable coarse step. The finer D=5 grid gave .435–.464. The larger absolute numerical uncertainty there merits caution. The D=4 and D=5 staggered launches also left appreciable concentrations.

At outer radius 4800 and times 11200–12800, the common-chirp m₅₀ ranges at L=78 were .149–.470, .415–.489, .779–.782 and .428–.429 in ascending D. The free controls in every dimension fell below .012. These long runs use the coarser spatial grid. They establish finite-time numerical retention only. A tighter or longer concentration on a given trajectory is not a proof of stronger orbital stability.

The clearest separation between existence and formation occurs at L=32. Radial ground states exist in D=4 and D=5 by the trial-energy test. The common-chirp launch left .561–.563 of the action inside radius 50 in D=4 over the final window, but only .0000135–.0000311 in D=5. An available bound state need not form from a given collision.

## Numerical limits

The 65 records include two deliberately retained failures. In matched D=5, h=.5 and Δt=.125 became nonfinite at the sampled times 584 and 456. Both chirps were rerun with Δt=.03125. Halving this smaller step changed the common-chirp m₅₀ by at most .00351 through 6400. The failure is evidence of a timestep problem. It is not evidence of physical collapse.

* With D=3 the maximum m₅₀ discrepancy through 6400 was .00154 under grid halving and .000032 under domain doubling. The R346 three-dimensional results agree closely despite a different origin stencil. At D=4,5 with L=1 the grid discrepancy was below .000045.
* Through 3200 the m₅₀ discrepancies between successive h=.5,.25,.125 runs were .0798 then .0454 for D=2,L=1, .0111 then .00284 for D=4,L=78, and .0925 then .0365 for D=5,L=78. The strong D=2 and D=5 runs support qualitative concentration more reliably than its exact amount or phase. The largest fraction inside just two grid steps in D=5 fell from .0176 to .000754 to .000024. These runs do not show a concentration confined to a fixed number of grid cells.
* Changing the scalar wall to reflecting altered m₅₀ by as much as .0585 for D=2. Doubling the outgoing domain changed it by at most .00301 there. In D=5,L=78 doubling the outgoing domain changed it by at most .00217. There is no finite matter propagation speed assumed.
* The largest action drift on finite rows was about 2×10⁻¹¹. In the strongest D=5 early run the energy-plus-export discrepancy at the finest resolution was 1.62×10⁻⁵ against initial energy .00181. The finest D=4 matched value was 3.58×10⁻⁶. Energy error, phase sensitivity and finite duration limit any inference about detailed final profiles.

[Proof and conditions](theorem.md) · [Initial protocol](protocol.md) · [Follow-up](extension.md) · [Resolution checks](precision.md) · [Replay and data key](methods.md) · Checks (`checks.log`)

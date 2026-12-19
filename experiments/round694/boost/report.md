# R694 · Momentum measured on tilted time slices

**Opposite Lorentz boosts of forming radial fields reproduce the finite-aperture momentum derivative.** Across 24 early snapshots and aperture combinations the maximum discrepancy in units of aperture energy was 749, 187 and 46.7 ppm as the timestep halved twice. Extrapolating the discrepancy from the two finest steps brought it below .4 ppm. Leaving out the change of simultaneity can move the result by over 3300 ppm. The aperture correction remains measurable in both internal preparations.

This test measures the momentum of transformed histories directly. It assumes the Lorentz transformation of a classical scalar and does not force the core, prepare a fresh moving state or test the microscopic origin of a common speed. It provides a check independent of inserting the predicted shell formula as the measurement.

## Input and observable

Use the selected [R654](../../round654/formation/report.md) launch and the [R665](../../round665/rotation/outcome.md) random66514 launch reconstructed in [R686](../../round686/charge/report.md), an unpinned 125-field orig sector with W uniform. Physical space is spherically symmetric. The two orientations are internal initial data. The radial outer boundary is 800 and the sponge begins at 400. It can influence the sampled histories. All apertures and their tilted samples remain inside the unforced region. The beta tapers χ are centered on 80, 120 or 160 with width 80. Set w=−χ′ and vacuum amplitude one.

At lab time t₀, write lab radius r and cosine μ=z/r. A boost of speed v along z maps this time slice into the rest history by

    τ=t₀−γv rμ,    R=√[r²+(γv rμ)²],    ν=γrμ/R.

At (τ,R), let p=X_t and g=X_R. The directly measured momentum is

    P_z(v)=−2π∫χ r² dr ∫_{−1}¹ dμ γ² ⟨(p−vνg)(νg−vp)⟩.

All 125 components enter pointwise, with cell average ⟨·⟩. The code evolves the Cartesian fields in radial form R(X−1), retains only short segments t₀±10 through R=212 and interpolates both dimensions with degree-five local polynomials. Derivatives are taken from the interpolant itself. Odd extension through R=0 is applied to R(X−1). A Gauss–Legendre rule integrates angles and a radial grid sum includes χ. A separate equal-time calculation uses the ordinary second-order centered velocity and fourth-order radial slope.

Compute [P_z(v)−P_z(−v)]/(2v) for |v|=.04,.02,.01,.005. Take (4I(.005)−I(.01))/3 as the primary v→0 estimate. The nominal prediction from [R686](../../round686/charge/inertia.md) is

    I = E + Hₚ/3,     Hₚ=∫w r Π_rr d³x,
    Π_rr = ⟨p²+g²⟩/2 − V.

No stress or potential appears in the transformed momentum integration. The identity follows from local momentum conservation, including the −z∂ₜj_z term induced by the tilted rest time. Independently differentiating the boosted integrand in spherical symmetry gives

    I_direct = ∫χ ⟨ p² + g²/3 + r(g X_tt + p ∂ᵣp)/3 ⟩ d³x.

This second pipeline tests the derivative without finite v and without applying the virial identity. For a control that uses the wrong time τ=t₀ in the boosted gradients, the last two terms in parentheses disappear. The controls omit simultaneity in sampling the derivatives while keeping their local tensor transformation. They are not intended as valid Cauchy preparations.

## Early checks

Probe t₀=100, 500, 1500 and 3000. At h=1, dt=.03125 the following are the R120 numbers. Errors are in ppm of E. The untilted column subtracts the direct result from the time-omitting control at |v|=.01, so it also contains finite-velocity bias.

| Orientation | t₀ | E | Hₚ/3 | Direct I | Direct minus prediction ppm | Untilting ppm |
|---|---:|---:|---:|---:|---:|---:|
| Selected | 100 | 12.15646 | .04627 | 12.20321 | 39.3 | −2154 |
| Selected | 500 | 12.37443 | .02256 | 12.39745 | 37.7 | −455 |
| Selected | 1500 | 13.44384 | .02183 | 13.46613 | 34.2 | +2393 |
| Selected | 3000 | 11.44095 | .01802 | 11.45938 | 35.6 | −87 |
| Random | 100 | 12.15638 | .04632 | 12.20319 | 40.1 | −2081 |
| Random | 500 | 12.36528 | .02250 | 12.38826 | 38.4 | −392 |
| Random | 1500 | 13.43416 | .02170 | 13.45637 | 37.8 | +1334 |
| Random | 3000 | 11.45878 | .01844 | 11.47764 | 37.4 | +1087 |

On the finest early runs, doubling angular nodes from 12 to 24 changed the response by less than .001 ppm at .01 and .02. Halving the radial integration interval on the same interpolated history changed it by less than .003 ppm at .01. The difference between the two finest velocity extrapolations reached 2.33 ppm. A single |v|=.04 could differ from the primary estimate by 1324 ppm. Opposite momenta sum to numerical zero by reflection symmetry of this radial problem. That is a consistency check rather than a separate independent trial.

### Discretization check

The direct boosts use a continuous time interpolant while the nominal prediction uses the synchronized leapfrog velocity. Substituting a fourth-order derivative in the rest E and Hₚ reduces the largest h1 early discrepancy at dt=.03125 from 46.73 to 7.46 ppm. In the direct tangent expression, use second-order time differences p₂ and a₂=X_tt, or fourth-order versions p₄,a₄. The direct tangent evaluated with p₂,a₂ agrees with the corresponding rest-energy plus shell prediction to .924 ppm at h2 dt=.125 and .059 ppm at h1 with the same timestep. This is approximately fourth order in space. At h1 dt=.03125 the tangent using p₄,a₄ agrees with the direct finite-boost extrapolation to .188 ppm.

The residual after upgrading the rest velocity is dominated by the difference in acceleration of a time interpolant and the actual centered discrete equation. The term ∫χ r⟨g(a₄−a₂)⟩/3 reduces the maximum remaining discrepancy to .21 ppm on the finest grid. These are comparisons of numerical definitions on the same evolution. Extrapolating the signed discrepancy at matched epochs, rather than extrapolating the solutions themselves, gives maxima .185 ppm for selected and .398 ppm for random using dt=.03125 and .0625. The coarser random pair gives 4.76 ppm. No continuum trajectory error bound follows.

## Late endpoints and composition

The late direct measurements give a second test of the derivative at t₀=30000 and 40000. The maximum raw error across both orientations, both times and three apertures was 2508.05 ppm for (h,dt)=(4,.25), 603.08 for (2,.125) and 150.85 for (1,.0625). Upgrading the rest velocity gave 491.83, 116.09 and 29.37 ppm. Each refinement approximately quarters the error. Here h and dt change together. The early fixed-h and fixed-dt tests above separate the two effects. At h1 the velocity extrapolation difference stayed below .86 ppm.

| Orientation | t₀ | R120 E | Hₚ/3 | Direct I | Direct minus prediction ppm | (S−direct I)/E ppm |
|---|---:|---:|---:|---:|---:|---:|
| Selected | 30000 | 11.80418 | .01659 | 11.82237 | 134.9 | −3265 |
| Selected | 40000 | 11.25884 | .01432 | 11.27467 | 134.5 | −1341 |
| Random | 30000 | 11.59178 | .01601 | 11.60954 | 150.4 | +926 |
| Random | 40000 | 11.50260 | .01551 | 11.51983 | 149.8 | +1739 |

The instantaneous source S gives opposite signs for the two preparations here. Comparing only endpoints can misrepresent an entire window. For a separate time-average test, evaluate I from the equal-time E+Hₚ/3 throughout each interval. Only the discrete epochs above have direct tilted measurements. In the notation of [R680](../../round680/charge/report.md) and [R686](../../round686/charge/report.md), with bars denoting time averages, use

    gap = (bar S − bar I − Bdt)/bar E,
    endpoint = −[D(b)−D(a)]/[(b−a) bar E],
    shell = −(4 bar Hₚ/3 + bar Hᵧ)/bar E.

Here Bdt is the leading leapfrog correction to the virial identity. The gap is a corrected numerical balance, with the actual uncorrected source and inferred I also recorded in window.log. R120 values at h=2 and dt=.125 follow in ppm.

| Interval | Selected gap | Endpoint | Shell | Random gap | Endpoint | Shell |
|---|---:|---:|---:|---:|---:|---:|
| 100–500 | 5832.69 | 5359.05 | 473.30 | 5628.78 | 5161.32 | 466.80 |
| 500–1500 | −2204.97 | −3246.58 | 1041.57 | −1467.69 | −2512.29 | 1045.26 |
| 1500–3000 | 443.35 | 504.19 | −60.67 | 382.20 | 308.69 | 72.97 |
| 30000–40000 | 2138.12 | 24.90 | 2113.28 | 2168.37 | 4.53 | 2163.93 |

Late R120 closure errors are −.063 and −.080 ppm. The corrected gap changes from 3372 to 1484 ppm for selected and 3348 to 1517 ppm for random when the aperture grows from 80 to 160. The difference between preparations reverses sign across these apertures. At R120 the gap itself moves by 75 and 73 ppm between h4 and h2, larger than the 30 ppm orientation difference at h2. Closure of a balance law does not bound the physical uncertainty of each term.

The dominant late effect is stress in an open aperture. The early interval is sensitive to the launch and endpoint terms. Neither establishes a composition-dependent violation for a whole isolated object. The test leaves the passive acceleration in a specified external field, the equivalence of a separately evolved boosted state, and the emergence of microscopic Lorentz symmetry open.

## Reproduction

From round694/boost run `sh replay.sh` to score the saved numerical tables. `REBUILD=1 sh replay.sh` rebuilds the CPU evolutions, quadratures, derivative tests and window estimates using clang++ on macOS and the round408 clocks Python environment. gen.py and window.py derive local evolution sources from the R686 radial.cpp and modified.cpp. The two initial conditions are sel.bin and rnd.bin. Tilted time blocks pass through a pipe and remain in memory. The saved working directory is under 1 MiB.

The full snapshots and controls are in results.log with the cross-checks in compare.log. The short R120 summary is in compact.log. window.log contains the independent time averages. The signed velocity and sampling controls are in boost.py and direct.cpp, with kind 1 for untilted sampling and kind 2 for radial quadrature refinement.

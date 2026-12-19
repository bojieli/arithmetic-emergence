# A delayed field can retain an expanding packet in the reduced theory

At four binding times a packet prepared with the stationary density and zero initial field retained 98.09–98.28% of its wave action inside twice its initial RMS radius. The corresponding free packet retained 7.44%. This compares the dynamics of the [R366 approximation](../../round366/binding/report.md) with and without the assumed scalar interaction. The approximation conserves total wave action by construction. It cannot establish that the microscopic model conserves action or produces stable objects.

## Scaling and spectral exposure

Use units of energy per label, summed over space. The lowest frequency m is 0.35943567. At RMS radius R the stationary envelope scale ℓ=R/4.63519 gives action A=4π/(m³ℓ), from matching A/(2mℓ²) to m²A²/(8πℓ). The time unit is 2mℓ² and the binding time is that unit divided by 0.10851314. This is inverse binding energy per action, not an orbital period. We solved the radial stationary equation and integrated the squared normalized sine transform below kℓ=.069ℓ. We subtracted from unity to estimate the complement.

| R | Binding time | Action outside the R367 sufficient ball | Predicted central field magnitude |
|---|---:|---:|---:|
| 16 | 78.94 | 62.31% | .205 |
| 20 | 123.34 | 44.60% | .131 |
| 40 | 493.36 | 3.365% | .0328 |
| 80 | 1973.44 | .00341% | .00820 |
| 160 | 7893.75 | below 10⁻⁹ fraction | .00205 |

These are continuum envelope spectra, before lattice sampling and nonlinear evolution. Outside the [sufficient ball](../../round367/resonance/report.md) resonance remains undecided. The complement is not a predicted loss. Larger packets improve both the weak-field approximation and spectral concentration, while the required time grows quadratically. The central values for R=16 and 20 warrant particular caution.

## Equations and checks

Let u be the unit-normalized radial matter amplitude, with the radial Jacobian absorbed, r the radius in units of ℓ, and W/r the attractive potential in dimensionless units. With c=2mℓ, the assumed equations are

    i uₜ = −uᵣᵣ − 2(W/r) u
    Wₜₜ = c² (Wᵣᵣ + |u|²/r)
    E = ∫ [|uᵣ|² − 2W|u|²/r + Wᵣ² + Wₜ²/c²] dr.

The matter field has zero endpoints. W vanishes at zero and satisfies Wₜ=−cWᵣ at the outer boundary. The outgoing power is 2Wₜ²/c. The stored radial energy is defined in W variables, which shifts a surface term relative to integrating the three-dimensional gradient over a finite ball. W tends to a constant for an isolated static monopole. A pulse traveling inside the box can still carry energy far outside the core.

The solver uses a symmetric split, a Crank–Nicolson kinetic step, exact potential phases, leapfrog wave evolution and exponential damping of the half-weight endpoint velocity. The mass per cell is |uᵢ|²; its sum is unity. All 100 [primary](protocol.md) trajectories used the same five radii with four numerical settings and five preparations. At fixed measurement radius 2 × 4.63519 the narrower and wider zero-field profiles retained at least 94.87% and 96.46% respectively. The initially matched static profile retained 98.28%. The primary criterion was at least 80% at four binding times. Over all primary runs the maximum absolute budget error after outgoing flux was 0.0000277 and the norm error was below 3 × 10⁻¹². Final retained fractions changed by less than .00048 with mesh refinement, .000007 with box enlargement and .000005 with time refinement.

## Outward motion and duration

An [exploratory test](expand.md) replaced the stationary profile by a Gaussian with equal RMS radius. The quadratic phase contributes a fraction f of the initial unphased kinetic energy. This is a radial expansion. The total momentum vanishes. We used zero field, the matched static field and free controls. The initial Gaussian was supplied in every case.

At R=20, zero field and f=0,.25,.5,1,2,4 the fine-grid retained fractions at four binding times were .9724, .8335, .5593, .2443, .0748 and .0198. The first two exceed the declared primary criterion. The sign of the initial static energy alone does not predict that criterion. The matched static f=.5 case had negative energy yet retained just .549. The larger-box change was below .000003 for all 108 short Gaussian trajectories. An initial execution attempted to load unnecessary stationary data for a new grid and stopped. The corrected Gaussian initializer is independent of those files.

![Outward packet evolution](retention.svg)

The extended runs at mesh .08 used R=20, zero field and outer radii 480 and 640. Changing the radius changed the central fractions by at most 4.1 × 10⁻¹². The field travels about 457 radial units by the final measurement, so neither outer boundary explains the large recoveries. The matter equation has no strict finite speed. The outer fifth of the larger box contained less than .000009 of the action at sampled times. At f=.5 the retained fraction went from .558 at time four to .854 at eight and .765 at sixteen. At f=1 the fraction rose from .243 to .620 between four and sixteen. At f=2 it fell to .010. Even f=0 retained .971 at sixteen while the RMS radius more than doubled. A small escaping fraction can dominate that radius. Neither a central fraction at one time nor the RMS radius alone measures permanence.

## Reproduction

Run bash remote.sh. data.txt columns are R, 100 times radial step, domain, time refinement, mode, binding times, central fraction, RMS radius, fraction beyond .8 domain, norm error, energy, outward energy, budget error and central W/r. Modes 0,1,2,3,4 mean stationary field, zero field, free, narrower and wider. expanded.txt and long.txt prepend f. See profile (`profile.txt`), checks (`summary.txt`) and long-run checks (`longcheck.txt`). Radius choices, times and wave normalization carry over to a separate microscopic comparison. No evidence here establishes spontaneous assembly or late-time stability.

## First direct lattice comparison

The separate GPU run evolves all five labels of the R365 seven-node law with d=2,h=.5 at R=16. See the [microscopic study](../lattice/) for the energy assignment, profile and outer boundary. We independently scored the first five completed histories. For replay, run cross.py on cloudml inside a copy of snapshots. The results (`cross.txt`) distinguish the quadratic first-character proxy inside 2R divided by its initial total from the same quantity divided by its remaining total. Neither is a conserved action. The energy within the same region supplies a different observable.

With no initial mean field at four binding times the two fractions are .8299 and .9793. The envelope gives .9809 by construction of its denominator. The agreement of conditional fractions hides a substantial discrepancy in total first-character content. Over the last three binding times ending at 10.13, the zero-field run averaged .8443 of the initial proxy and .8981 of the initial energy inside 2R. The prepared-field run gave .9447 and .9607, the linear control .0505 and .0481. The latter uses the same initial mean field as the prepared case. It evolves independently of the first character in the free law. The primary spatial box has 230³ sites with five labels and a damped exterior. The prepared-field late core proxy changed by less than .0003 in separate 290³ and half-step checks. These checks apply to that preparation only. The finite boundary, approximate action proxy, deliberately chosen initial shape and finite duration prevent an inference of permanent stability or spontaneous formation.

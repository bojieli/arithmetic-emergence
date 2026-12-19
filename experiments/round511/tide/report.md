# R511b · A finite clock responds to the square of a tide

For a B clock between two equal A clocks at ±220, nonlinear radial harmonics predict **+51.88 ppm** of phase-rate excess after uniform calibration and incoming scalar subtraction. R512's independent axial solver measures **+52.36 ppm** for reversed outer rotation, j=0. This nonlinear calculation followed the initial j=0 result. The earlier independent perturbative result was about +49 ppm. No tidal coefficient was fitted. The strongest check is the actual deformation of B, which the nonlinear prediction reproduces to 0.264% relative RMS in the complex quadrupole. A clock with spatial extent responds to tidal history even at a stationary symmetry center. No new propagating gravity polarization was introduced.

## Inputs and comparison

R466's isolated native B (.407) has monopole B=.908592572. The companions have isolated charge A=1.452589931 (.394591845) or C=1.674535513 (.38798). Denote their chosen charge by Q. Initial B profile and momentum use exact static scaling by ρ=1−2Q/D and ρ², coordinates by ρ. Take a Newtonian symmetric trajectory d''=−(B+Q/4)/d², d(0)=D, d'(0)=0. This is an imposed point-orbit approximation. The prediction for the monopole incident change relative to preparation is

    δc(T) = −(2Q/R) sqrt[(1−v)/(1+v)] + 2Q/D
    R = d(T−R),  v = d'(T−R).

Before release use d=D, v=0. Spherical regular continuation δc(t,r)=(1/2r)∫[t−r,t+r] δc(s) ds is the free wave with this central history. Carry it as an additive neutral field. Evolve deviations from prescribed incoming waves with the unprojected 25-component orig nonlinear force. A, B, C are independent isolated inputs. No partner tracks from R512 enter.

Measure the slope of the unwrapped phase of the internal x=0 counter-2 carrier W=Σ_z X(0,z) exp(4πiz/5) on integer times 900…1100. Use the identical slope functional for the integral of δc. The spherical residual is the change from constant-ρ phase rate divided by isolated rate, minus the incoming prediction. The extra angular contribution is computed relative to the rolling spherical rate. To compare with R512's matched uniform residual multiply that angular contribution by the rolling to isolated rate ratio (approximately ρ plus mean incident change) and add the spherical residual. This distinction moves D220 A by about 0.75 ppm.

| Spherical test, h2 | dt | incoming change ppm | constant scale error ppm | spherical residual ppm |
|---|---:|---:|---:|---:|
| A220 | .05 | −812.8105 | −1.0747 | −1.2767 |
| A220 | .1 | −812.8106 | −4.6951 | −1.3838 |
| A260 | .1 | −395.0478 | −4.0048 | −.6961 |
| A300 | .05 | −213.8799 | −.7676 | −.3756 |
| C220 | .05 | −981.3792 | −1.2045 | −1.5561 |

Smoothing the A220 acceleration front over 15 time units changes the spherical residual by .00025 ppm at dt=.1. Reversing the perturbation changes its sign with even contribution .0013 ppm at dt=.05. The orbit itself is approximate. R512 A220 reversed j0 measures a change of about −822.36 ppm between incoming and matched uniform shell, about 10 ppm more negative than the Newtonian prediction. All comparisons below concern the residual after each calculation removes its own scalar term.

## Perturbative derivation

Use X=X₀+ε Y Pℓ+ε²(Z+non-monopoles), with Legendre Pℓ normalized to 1 at the pole. The radial unknowns are r times the deviations from imposed fields. Y includes the neutral incident multipole. Z has zero initial data. Let F(X)=X L(X²), where L is the four twisted graph differences divided by 16, acting componentwise on its argument. At orders 0,1,2 the spatial force subtracted in the spherical equations is

    F₀ = X₀ L(X₀²)
    F₁ = Y L(X₀²) + X₀ L(2X₀Y)
    F₂₀ = Z L(X₀²) + X₀ L(2X₀Z) + [Y L(2X₀Y)+X₀ L(Y²)]/(2ℓ+1).

The Y deviation also feels −ℓ(ℓ+1)/r². The second-order source uses the spherical average of Pℓ². Distinct ℓ are orthogonal, so their quadratic shifts add. At r=0 a smooth nonzero ℓ vanishes. The order ε² central phase is Im(W_Z/W₀). The first nonzero shift for a pure quadrupole therefore scales as Q²/D⁶ at fixed history and size, up to orbital evolution, preparation scaling and deviations from a spatially uniform tide. There is no independent linear quadrupole term at the center.

A static pure −2Qr²/D³ tide with Gaussian taper beyond r=140 yielded +40.995 ppm for A220 dt=.05 and +14.483 for A260 dt=.1. Moving the taper from r=100 to 350 changes A220 dt=.1 from +39.43 to +44.95, so this approximation is too sensitive to the continuation. Replace it with the exact instantaneous Coulomb coefficient −2Q min(r,d)^ℓ/max(r,d)^(ℓ+1) for each even ℓ. Odd ℓ cancel. For the A220 quadrupole (h2 dt=.05), successive 200-unit slopes beginning at t=100,300,500,700,900 give +1.67, +10.53, +25.89, +42.13, +50.03 ppm. This strong memory precludes assuming a time-independent tidal coefficient from these runs. The analogous single-companion even-mode control at dt=.1 gives +12.80 quadrupole, +.19 ℓ4, +.08 ℓ6, near the R511 +13.27 ppm at dt=.05. The control omits odd modes and effects of acceleration of B.

Retardation was checked separately after the initial phase comparison. For either source, project the retarded field on a sphere by changing variable from direction cosine to propagation distance s. The velocity Jacobian cancels the Doppler denominator. For two equal companions and even ℓ this gives

    −Q(2ℓ+1)/r ∫ ds Pℓ((r²+d²−s²)/(2rd)) sqrt(1−v²)/d,

with d and v at t−s, and |r−d|≤s≤r+d. Splitting at s=t and increasing quadrature order from 10 to 14 while halving interpolated time spacing changes A220 ℓ2 by .00000033 ppm. The static identity holds to 2e−16. Retardation changes the late A220 result from +50.026 to +49.940, A260 +17.370 to +17.345 ppm. This is small compared with nonlinear corrections.

## Nonlinear angular convergence

For M modes, represent X by even Legendre harmonics ℓ=0,2,…,2(M−1) and apply the full cubic force at 4(M−1)+1 Gauss points. Reflection halves the work. This exactly projects the polynomial onto the retained harmonics, since the product of force and projection polynomial has degree at most 8(M−1). The same truncation is applied to incoming harmonics and the field. M=1 supplies the spherical reference. M=2 is exact through third order in the central response to a pure quadrupole since the induced second-order ℓ4 cannot couple to ℓ2 to yield an ℓ0 at third order.

| Companion and distance | Linearized ℓ2 backreaction | nonlinear ℓ≤2 | nonlinear ℓ≤4 | nonlinear ℓ≤6 |
|---|---:|---:|---:|---:|
| A220 | 50.026 | 53.226 | 54.150 | 53.910 |
| A260 | 17.370 | 18.191 | 18.398 | 18.390 |
| A300 | 7.169 | 7.403 | 7.453 | 7.453 |
| C220 | 67.572 | 72.237 | 73.522 | 73.236 |

All entries are ppm relative to the rolling spherical reference, h2 dt=.05. For A220 M=2, positive and negative unit quadrupole yield +53.226 and +43.697. Half strength gives +13.007 and +11.782. The even part at half strength divided by .25 is +49.58, close to the perturbative +50.03. The odd part divided by strength cubed is +4.90 vs +4.76 at full strength. The even growth and odd departure are both numerically resolved. Splicing in the exterior instantaneous ℓ0 change at r>d shifts M=4 A220 by +.018 ppm.

The original calibrated predictions were approximately +49 and +17 for A220 and A260. For A300 and C220 the predictions frozen before held-out launch were +6.74 and +66.43. The later nonlinear calculation implied +51.88, approximately +17.5, +7.00 and +70.49 respectively. These refinements used the same input parameters. The initial A220 j0 result was already known. R512 records the independent measurements, shell errors and phase spread.

## Angular check

At r=20,40,60 and all integer times 400…1100 compare complex Wℓ/W₀ in the independent R512 reversed j=0 experiment. Use RMS error divided by measured RMS. R512's own blind linear comparison uses the predicted RMS denominator and instantaneous forcing. Here the linear column uses retarded forcing. The nonlinear model uses instantaneous forcing.

| Case | ℓ | measured RMS | linear relative error | nonlinear ℓ≤6 relative error |
|---|---:|---:|---:|---:|
| A220 | 2 | .08140 | 7.66% | .264% |
| A260 | 2 | .04790 | 4.55% | .126% |
| A220 | 4 | .005048 | 71.8% | 5.18% |
| A260 | 4 | .001823 | 69.8% | 4.24% |
| A220 | 6 | .000369 | 73.4% | 34.7% |
| A260 | 6 | .000109 | 80.0% | 61.6% |

The in-phase normalized complex overlaps for ℓ=2 are .9999966 and .9999993. This strongly supports nonlinear tidal deformation of the same scalar clock. The small ℓ6 signal remains poorly predicted. The model excludes the companion's finite internal angular structure, massive waves, detailed launch transients, backreaction on the orbit and reliable matching outside the sources. The common central scaling and small spatial gradient approximation do not imply exact point-clock behavior at finite size. This calculation says nothing about massless helicity two or light bending.

## Replay

From this directory build each of core.cpp, quad.cpp, gal.cpp with clang++ -O3 -std=c++17 and output named after its stem. Use ../../round408/clocks/.venv/bin/python. Run incident.py, quad.py, moving.py, angles.py, transfer.py, retarded.py, gal.py, galtransfer.py, check.py and compare.py. Corresponding text outputs are result.txt and the script stems with .txt for the rest. The first eight scripts require the isolated native profiles only. compare.py also reads R512's W archives. All computations use CPU double precision, fourth-order radial differences, leapfrog, odd extension of r times even radial fields, center reconstruction (1.5u₁−.3u₂+u₃/30)/h, and outer radius 1160 for t≤1100. A220 perturbative h1 vs h2 dt=.05 gives +50.010 vs +50.026 ppm.

## Numerical controls

check.py increases the angular truncation from ℓ6 to ℓ8, which changes A220 +53.910 to +53.873 and A260 +18.390 to +18.388, in ppm relative to spherical. At ℓ≤6 halving h to 1 moves A220 by −.00074 ppm. Doubling dt to .1 shifts A220 to +53.493 and A260 to +18.184. The latter temporal uncertainty is much larger than radial or angular truncation errors.

## Post hoc transfer of the shell diagnostic

To test the remaining discrepancy, apply R512's fourth-order incoming derivative to the neutral component of the Galerkin response itself on the exact shell nodes h=1. The prescribed regular amplitude contributes the known central δc. The change in the outgoing receiver contribution relative to its uniform preparation is measurable because extended tails still source a small nonfree field at R=108. Subtract that change from the predicted calibrated residual. The same operation is applied by R512 to the total measured field. No orbit, phase or shell parameter is adjusted to these data.

| Case | blind perturbative estimate | nonlinear before shell | nonlinear with shell R108 | R512 reversed mean R108 |
|---|---:|---:|---:|---:|
| A220 | ~49 | 51.876 | 52.514 | 52.437 |
| A260 | ~17 | 17.532 | 17.705 | 17.685 |
| A300 | 6.74 | 7.003 | 7.068 | 7.062 |
| C220 | 66.43 | 70.490 | 71.413 | 71.331 |

Across all 12 combinations of these four cases and R100,108,112 the largest absolute residual error is .100 ppm. For example at A220 the predicted drop from R100 to R108 is .533 ppm, measured .531. The sign and magnitude arise mostly from additional anisotropic self contamination of the neutral channel. The spherical drift alone changes this channel by only −.0024 ppm at R108. The comparison is diagnostic and does not certify sub-ppm continuum accuracy. The nonlinear calculation uses dt=.05 as does the axial solver. The absolute incoming shift remains more uncertain than the residual. Run selftest.py then shellcompare.py once both R512 out.csv files have been generated. The final two recorded cases in the independent nonlinear prediction were made before consulting their held-out scores. This shell adjustment was tested after release of the R512 main results.

# R686 · Separating finite-aperture stress from time discretization

**Most of the R682 excess S/E−1 is a shell stress term, and most of the remainder is a leapfrog effect.** After subtracting both and accounting for the finite window, the selected radial analogue is within one part per million at h=4 and .05 ppm at h=2 for dt=.25. The correction is derived from a discrete product identity. It does not impose a relation between the scalar source and the energy.

## R682 data

Use [R680 definitions](../../round680/charge/report.md), vacuum amplitude one and means taken before division. Let ε=(bar S+δD+bar H−bar E)/bar E, with endpoint derivative δD and shell integral H. The continuum identity gives ε=0. The measured decomposition over 30000–40000 is in parts per million of the aperture energy.

| Octant | Energy | Source excess | −δD/E | −H/E | ε |
|---|---:|---:|---:|---:|---:|
| Main | 11.22677 | 5082.90 | −50.93 | 3911.02 | 1222.81 |
| Outgoing only | 11.47509 | 5342.65 | +20.76 | 4089.90 | 1232.00 |

The main residual changes from 1222.34 to 1223.29 ppm between the halves of this window. Resampling every 50 time units gives 1225.43 ppm. The archive diagnostics (`main.txt`) include all sampling strides and earlier windows. Neither the endpoint nor averaging cadence explains this residual.

For context, a static 1/r exterior with scalar monopole q contributes −H=q²∫w(r)dr/(8πr), with 1/r inside the integral and w=−χ′. This equals the tapered exterior energy in that ideal case. For the R682 aperture the inverse-radius average corresponds to radius 118.7684. Solving bar E=q−kq² for the smaller root, k=∫w(r)/r dr/(8π), gives 3790 ppm of predicted stress for main and 3874 ppm for outgoing only. These estimates explain the order of magnitude but miss 121 and 216 ppm respectively. The shell can contain massive matter, incoming energy, anisotropy and a shifted background. The exact measured stress is preferable. See static checks (`coulomb.txt`).

## Why a timestep term survives

For centered velocity v and leapfrog acceleration a the leading correction to the continuum balance is exactly

    Bdt = (dt²/8) ∫ (χ−r w) ⟨a²⟩ d³x.

The quantity to test is ε−bar Bdt/bar E. In a weak monochromatic core far inside the measurement radius this is motivated by the scale dt²ω²/8. The taper term follows from the same spatial derivative in the virial and is essential. Without it the h4 radial estimate at R120 would be 1294.56 ppm rather than 1227.76 ppm. The [discrete derivation](discrete.md) includes the small endpoint correction and limitations due to finite spatial stencils and sub-sampling. The formula uses the synchronized velocity and the actual acceleration in the solver. It is a correction to the measured balance at that timestep. It need not remove shifts in the trajectory produced by the timestep.

## Radial controls

Run all 125 active orig fields, spherical physical space, initial Gaussian selected as R654 or random66514 as R665. Remove stretching, use radius 800 and the radial R680 sponge starting at 400. The aperture is the R682 beta taper over R±40. Thus the radial analogues are not replicas of the Cartesian boundary. The radial solver records every two units from 30000 to 40000. The residual in this table uses the same trapezoidal rule on all columns.

| Initial state | h | dt | R | −H/E ppm | ε ppm | Bdt/E ppm | Corrected ppm |
|---|---:|---:|---:|---:|---:|---:|---:|
| Selected | 4 | .25 | 80 | 5538.49 | 1180.55 | 1181.36 | −.806 |
| Selected | 4 | .25 | 120 | 3510.05 | 1226.88 | 1227.76 | −.876 |
| Selected | 4 | .25 | 160 | 2511.09 | 1248.26 | 1249.12 | −.865 |
| Selected | 3.2 | .25 | 120 | 3512.75 | 1227.32 | 1227.67 | −.351 |
| Selected | 2.5 | .25 | 120 | 3514.86 | 1227.51 | 1227.63 | −.121 |
| Selected | 2 | .25 | 120 | 3516.27 | 1227.58 | 1227.62 | −.040 |
| Selected | 4 | .125 | 120 | 3451.52 | 305.55 | 306.44 | −.896 |
| Selected | 4 | .0625 | 120 | 3438.45 | 75.72 | 76.63 | −.906 |
| Random | 4 | .25 | 120 | 3580.70 | 1344.88 | 1345.43 | −.549 |

The uncorrected residual scales nearly quadratically with dt, while the remaining fraction changes little with dt at fixed h. A two-point dt² extrapolation at h4 from .125 and .0625 gives −.89 ppm. Spatial refinement reduces the corrected discrepancy. At dt=.125, h4 to h2 gives −.896 to −.063 ppm, close to the nominal fourth order. At dt=.25 the apparent order is somewhat higher and can include cancellation with sampling error. See all aperture measurements (`diagnostics.txt`).

For a separate full-step check on 30000–31000, compute the half-step dilation identity using the actual spatial stencil before integration by parts. The algebra closes to below 10⁻⁹ ppm at displayed precision. At h4 and dt=.25, R120, the −.5413 ppm corrected residual is −.08236 ppm from the spatial stress identity, −.46317 ppm from spatial integration of the acceleration term and +.00425 ppm from the endpoint. At h2 it is −.03234 ppm. Retaining every eighth sample at h2 changes that signed residual to +.08631 ppm. The tiny remainder can therefore be sampling-sensitive even when the main correction is robust. Full-step results (`exact.txt`) separate these terms.

## Forecast design

The R687 forecast (`forecast.txt`) was frozen before accessing R687 measurements. Transfer the difference between each radial run and the selected h4 dt=.25 radial run onto the R682 main octant means. The primary tolerance is 50 ppm absolute on ε and 400 ppm on S/E−1 and Q/E−1. The [R688 test](r688.md) separately committed the new acceleration diagnostic before its archive was accessed. Its primary target is absolute corrected residual under 10 ppm at h4 and h3.2, with the h3.2 magnitude smaller as a secondary test.

## Replay

Run sh replay.sh here for scoring or REBUILD=1 sh replay.sh for the CPU evolutions as well. The initial radial output files beginning sel_ or rnd_ retain inherited radius labels 60/120/180, but the calculation and [reader](radial.py) use the true aperture centers 80/120/160. The additional .dat files use the corrected labels. The forecast and code hashes are in freeze.sha256 and r688.sha256. Compiler-dependent last digits can differ after rebuilding.

## Inertia and limitations

The [independent boost calculation](inertia.md) gives the trace of a finite-aperture boost response as E plus one third of the **pressure** part of H. This is distinct from E and from the active source. A purely static monopole exterior at the R682 energy scale can by itself produce a roughly 2500 ppm apparent active-to-inertial mismatch. Only the full isolated periodic system under canonical Lorentz and quartic hypotheses has the composition-independent equality. The archive contains no independent boosted-body measurement.

A short CPU Cartesian test of the extra diagnostic on the stretched Gaussian over 0–80, dt=.25, gave −.152, −.064, −.027 and −.010 ppm after the endpoint correction for h=10,8,6.25,5 respectively. Recording every unit instead of every solver step left approximately +.4 ppm at h=5. See checks (`cartchecks.log`) and run sh cart.sh followed by cartcheck.py to regenerate them. No GPU executions were performed by this round. Parent rounds R687 and R688 handle independent GPU scoring.

# R458 • How much matter survives under the original finite rule near weak binding?

Continuum radial approximation with all 25 real fields, no pin or noise. Initial conditions are revised-rule branch profiles, so changes include relaxation. Frequencies label the preparation. Conversion into a second pair and loss of localization are different observables. The quantities below avoid charge-based detection.

## The first 15000

For h=1, dt=.05, absorber begins at 400, compare averages t=5000..6000 and 14000..15000. Net outward energy is the difference of the time integrals of signed energy flux at r=200 averaged over these windows, divided by initial grid energy. Positive indicates net transport outward. The next three columns repeat with h=.5 alone, dt=.025 alone or an absorber at 800 alone. Last column is absorbed energy as a percentage of initial energy in the base run.

| rev start ω | J | binding % | orig outward % | finer % | shorter step % | farther % | removed % |
|---|---:|---:|---:|---:|---:|---:|---:|
| .407 | 25.47 | .681 | .2083 | .2083 | .2059 | .2073 | .07815 |
| .4085 | 23.24 | .564 | .0831 | .0831 | .0816 | .0805 | .05386 |
| .4089 | 22.60 | .533 | .0577 | .0577 | .0572 | .0512 | .04151 |
| .410 | 20.72 | .447 | −.0060 | −.0060 | −.0061 | −.0033 | .01293 |
| .412 | 16.71 | .289 | .0020 | .0020 | .0020 | .0088 | .00473 |
| .414 | 11.24 | .130 | −.0409 | −.0409 | −.0409 | −.0310 | .00275 |

The first three runs resolve outward transfer that decreases across the prepared frequencies. R447's opening of a channel at .408825 in perturbation theory does not produce a visible jump in this finite-time, fully nonlinear integrated observable. We do not establish that the carrier remained fixed or that the radiation has reached large distance. The three weakest starts change the sign of the integrated transfer across this sequence. At .414 the initial E200 already excludes ≈0.14% of grid energy. A net inward interval is possible as the halo moves. The absorber accumulates positive work from waves of earlier epochs. It cannot identify what portion originally left the core during these exact windows.

Rev controls have outward magnitudes below 0.000005%. Fine h and dt refinements resolve the signed changes; the exterior matters particularly at .412. E50 behaves nonmonotonically. At .4085 E50 grows by 4.06% of total energy as E200 falls by .083%. A fixed small-radius diagnostic would be misleading.

## Current balance

With u=r(X−1), v=∂tu and A(z,j)=.4 sin(4π(z−j)/5)−.8 sin(2π(z−j)/5), measure I=4π h Σ〈v·Au〉 through i=c, where c h is the extraction radius. This matches I=N₂−4N₁ in the convention in form.py. The lattice current is computed independently over crossing links. Each link contributes −4π h Dᵢⱼ〈uⱼ·Auᵢ〉, where i is inside, j outside, and D is the fourth-order second derivative. Internal links cancel by antisymmetry. Thus ΔI plus integrated outward current measures local violation. The flux and source use trapezoidal time quadrature every step. Energy uses physical spatial derivatives and Simpson integration as in R444.

At .407, I decreases by .20802%, outgoing current contributes .20823% of initial I. The unaccounted change is 2.1 ppm, shifting to 3.8 ppm on time refinement. Across the base sequence ΔI plus current has magnitude below 3.1 ppm. This measured near-balance is far more restrictive than total energy conservation alone. It need not imply an exact hidden symmetry. In particular the two windows need not agree on phases of reversible small torques. See scores.txt for every control.

Direct force check through t=2000. Summing the local torque of the nonlinear force over the interior agrees with ΔI plus current to 6×10⁻¹⁴ of initial I across both orig and rev tests. The max accumulated orig torque relative to initial I reaches .00102 and .0000155 at .407 and .414. Thus the smaller-window residuals do not mean exact instantaneous conservation. A charged free packet initially failed at 2.68×10⁻⁹ due to a tiny nonzero radial value at the origin. Enforcing u(0)=0 reduces this to 1.93×10⁻¹⁴ (check.txt). The localized starts always had u(0)=0.

## Distant follow-up

Extract at r=500, h=1. Average cumulative flux in t=5000..10000 and 35000..40000 and report the difference divided by initial energy, in percent. The absorber begins at 800 or 1600. See large_results.txt, outer_results.txt, windows.txt.

| ω | dt=.05, edge 800 | dt=.025, edge 800 | dt=.05, edge 1600 |
|---|---:|---:|---:|
| .407 | .14409 | .14648 | .15850 |
| .4085 | .12127 | .12414 | .14074 |
| .4089 | .09762 | .09368 | .10565 |
| .410 | .03711 | .03661 | .03812 |
| .412 | .00449 | .00449 | .00533 |
| .414 | .001229 | .001228 | .002173 |

**The ordering survives every distant check.** At .414 the fractional energy transfer relative to .407 decreases by a factor of about 73–119. The outer boundary strongly affects the smallest signal. Rev control at .414, dt=.05 edge 800 gives +0.00000009%. Cumulative outward I tracks cumulative energy transfer closely, with ΔI plus outgoing current within 1.6 ppm of I0 for the listed starts and controls.

This shows weaker net transport in a finite measurement window. At .414 the last two successive 5000-unit differences actually turn inward for edge 800, and the smallest E250 stays above 99.9% of initial grid energy at dt=.05. The width of the object grows toward the free-wave threshold as J and binding fraction decrease. This sequence does not establish finite-mass stable matter. Independent of absorber accuracy, a distant detector sees different group delays across channels. The measured flux includes transient relaxation and halo motion. It is not an asymptotic power formula.

## Replay

Use sol1.0.npz and radial.py copied from R447. The complete simulation replay is sh job.sh, then sh large.sh, sh outer.sh, sh torque.sh sequentially in this directory on a Linux CPU host with SciPy, NumPy and g++. Logs should be redirected to job.log, large.log, outer.log and torque.log respectively. Initial live scheduling used R444 completion gates, removed for standalone replay. Originals remain at cloudml3:/public-tools/r458. For analysis only extract short.tar.gz, extra.tar.gz and outer.tar.gz into a clean directory and run score.py, measure.py, outer_score.py, windows.py, ratios.py and check.py there. Use only the r=250 and 500 energies of distant runs. The innermost r=125 endpoint in those logs uses an odd number of Simpson subintervals and is excluded. The short run endpoints r=50,100,200 have even counts.

Further diagnostic (diagnostic.py). At edge 1600 the .414 start remains at ≥99.9006% of the grid's initial energy inside 250, versus ≥99.199% for .407. The oscillatory span of I plus outgoing current at .414 is 29.8 ppm and at .407 it is 2020 ppm, far larger than the change between long-time means. In .414 the last four consecutive differences of 5000-unit cumulative-flux averages are negative. The endpoint relaxation signal is therefore sensitive to where the averaging starts. This is another reason to avoid reporting a lifetime.

Window audit (window_shift.py). Shifting the initial window to 10000..15000 reverses the weakest signal at all three distant settings. At edge 1600, .414 changes from +.00217% to −.000216%. Shifting to 15000..20000 also reverses the order of .407 and .4085 at edge 1600. The ratio 73–119 is limited to the specified observation horizon. It cannot be extrapolated as a relative rate.

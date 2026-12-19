# R496 — Two freely falling original clocks and the velocity contribution

**The extra slowdown is resolved for both clock profiles.** In freely evolving native orig pairs, the retarded static source alone leaves an additional negative drift almost equal to the time integral of the kinetic correction. In the cleanest compact pair the isolated correction is 559 ppm and the combined residual 0.22 ppm, smaller than the numerical uncertainty. Across the two clock types and two separations the observed-to-predicted kinetic ratio ranges from .945 to 1.109 at the finest timestep. Preparation and phase still matter, especially with the broader source.

## Measurement and controls

Use R466 native four-harmonic A (.394591845) and B (.407) in a 25-component orig cylinder on cloudml2. The two isolated scalar monopoles from r=120–180 are 1.45258993 and .90859257. Each object starts at rest with its R479 ambient scaling and no applied kick. Compare isolated controls, unscaled launches, relative counter shifts j=0,1,−1 and diagonal and mixed pairs. The outer boundaries are at least the observation duration plus about 25 units away from the centers. Lengths, signal speed and spatial dimension are inputs. GPU kernels use leapfrog and fourth-order spatial derivatives. A D=120 validation at h=2 dt=.125 gives −.012937226 versus −.012937221 from R479's CPU implementation.

Track the left and right intensity centroids at each step (counter-2 power on axis, recentered half-width 40, six iterations). Differentiate positions by cubic Savitzky–Golay fits spanning 41 time units. Interpolate the complex counter-2 component at the first x cell on each path and unwrap its phase. Normalize slope differences to an isolated run at identical h and dt. The spatially resolved readout uses the same aperture for both clocks. No velocity inferred from timing. The prediction uses measured trajectories and a charge fixed before observing motion.

First series D=180,220 ran to 600. At D=180 t=450–600 the h=1.5 dt=.1 in-phase AA case gives −.0089605 compared to instantaneous scalar −.0086913 and kinetic −.0003102. Residual ≈+41 ppm suggested source retardation. For B as source of an A clock the same window has much greater phase dependence, and the later retarded kinetic ratio is 1.79 at j=0 versus 1.02 at j=1. These limitations motivated the larger-separation comparison and follow-up protocol.

## Retarded prediction fixed before the long comparison

For reception at t at measured point X, solve R=|X(t)−Y(t−R)| using partner trajectory Y. Let u be partner velocity toward X at the retarded time. The scalar point-source prediction is S=A_source sqrt(1−u²)/[(1−u)R], with local multiplier 1−S. This is the retarded Green function of the wave equation for a point charge with laboratory strength reduced by 1/γ. A constant velocity along the line of centers cancels the leading Doppler and distance corrections. This approximation neglects source deformation and tidal response. The measurement windows use no pre-launch retarded points.

Integrate −S and (1−S)(sqrt(1−v²)−1) separately, then fit slopes on the same time window as phase. Denote them G and K. The reported ratio is (observed−G)/K. It would be zero for a purely scalar time correction, unity with the predicted kinematic contribution. It is a diagnostic conditional on the monopole prediction. No adjustable coefficient enters the prediction.

### t=900–1100, h=2 dt=.05, initially aligned

All rate differences below are ppm of the isolated clock. The first letter indicates the receiver, the second its partner.

| initial D | clocks | G | K | observed−G−K | ratio |
|---|---|---:|---:|---:|---:|
| 220 | AA | −7691.2 | −559.14 | +.22 | .9996 |
| 220 | AB | −4656.5 | −209.45 | −22.89 | 1.1093 |
| 220 | BA | −7457.1 | −538.84 | +10.77 | .9800 |
| 220 | BB | −4521.6 | −200.60 | −9.00 | 1.0449 |
| 260 | AA | −6092.5 | −262.16 | −.60 | 1.0023 |
| 260 | AB | −3743.3 | −99.81 | +5.51 | .9448 |
| 260 | BA | −5991.9 | −256.74 | +3.36 | .9869 |
| 260 | BB | −3683.2 | −97.77 | +1.15 | .9883 |

The D=220 AA retardation correction adds 31.7 ppm in rate, BB adds 10.8 ppm. R499's independent point-orbit estimates were 31.565 and 10.648 ppm. The nonzero residuals do not permit a claim of exact universality. The independent spatial phase gradient relative to the predicted local boosted carrier ranges .9944–1.013 in these eight cases. Comparing h=2 to 1.5 at dt=.1 changes the ratio by less than .001. At D=220 AA, dt=.2,.1,.05 gives ratios 1.0342,1.0060,.9996. BB gives 1.0765,1.0501,1.0449. These variations exceed AA's final deviation from unity. With the broad B source, changing counter shift at dt=.2 changes the ratio by up to .128. Unscaled controls range .679–.958, retaining the sign but warning against an accuracy claim on the prepared states alone. Aperture sensitivity under recentering is ≤.005 in ratio. The .001 screening criterion for a clock is larger than every kinetic contribution and cannot by itself resolve the effect.

## Scope and replay

These are 154 evolutions including controls, with 104 short and 50 long runs. Same-family clocks, internal y and w uniform, physical axial symmetry, and no demonstration of lifetime. No phase shifts were independently randomized beyond the three specified translations. For a reproducible replay put evolve.cu and scripts on the GPU host with R466 native files, compile with sh build.sh, invoke run.py, long.py and extra.py with lane argument 1 or 2 and a matching free GPU. Each script skips existing outputs. Run sh harvest.sh locally to refresh the summaries. The raw axial arrays remain at the host recorded here. The local compact folder contains reduced full-cadence tracks, phases and rest phases. rescore.py independently reproduces all 624 half-width-40 retarded residuals from them to 8e−15. checks.py summarizes phase, timestep, spacing and launch controls from retarded.csv. The similarly named scores.csv holds the initial instantaneous protocol.

# R1258 | Changing the second clock changes the cancellation delay

**The 360-unit delay fails after replacing the central mode with the second ordinary harmonic.** Both new preparations remain well localized. The slower of the two responses passes all timing tests after an exploratory delay change to 618. For the more compact equilibrium, spacing 377 reduces late oscillations but leaves an early timing failure.

## Two choices of launch scale

Keep the R1249 first ordinary mass .41562694 and change the second mass from .35943567 to .67249851. In this feedback reduction, internal species enter through their masses and the two rotation amplitudes. Consequently this test cannot distinguish graph representations with identical masses. Both [normalizations](protocol.md) were fixed before solving.

For Nⱼ=∫Aⱼ²r²dr the primary choice keeps N₀=N₁=10.18370. The control keeps N₀ and m₁²N₁ fixed so N₁ becomes 2.90914. The latter preserves the integral of the source before multiplication by ρ. The actual mean source ρΣmⱼ²Aⱼ²/2 changes with the equilibrium. Neither rule fixes the charges or physical size.

[prepare.py](prepare.py) continues the nodeless R1249 solution in 18 squared-mass steps, solving the final boundary problem at two domain sizes. Profile differences are below 1.5×10⁻¹². Radii are for 50% and 90% of nonneutral energy, in the same spatial units as the aperture. The last column gives the initial fraction inside radius 24.

|Preparation|ω₀ / ω₁|Mean depletion at 0|R50|R90|Inside 24|
|---|---|---:|---:|---:|---:|
|R1249|.39227 / .34108|.1040|17.96|31.28|73.68%|
|Equal norms|.34345 / .51256|.4148|7.22|13.02|99.70%|
|Matched bare source|.38668 / .60901|.1575|11.56|21.48|93.77%|

Profiles and energies (`profiles.csv`) · Grid check (`grid.csv`) · Equal norms (`norm_profile.txt`) · Matched source (`source_profile.txt`)

## Fixed delays

Repeat the [R1254](../../round1254/echo/report.md) signed scalar cycles with two 96-unit ramps per cycle and integrated center shift ±5.12. The only model change in the five-field solver is the second mass, also used for its forward detector. Match each driven signal to its own rest phase through time 3104. For each ordinary mode and their difference require absolute age discrepancy ≤.05 through time 3072 and absolute interval rate ≤500 ppm for every predicted duration ≥32. Use .5 cadence, h=.25 and .5, dt=h/4.

Below are worst absolute full-record errors over both signs at h=.25, primary forward detector. Individual columns take the worse of the two modes. The final column is a separate diagnostic, RMS of the sign-odd pair age on 1200…3072.

|Preparation|Delay|Individual ppm|Pair ppm|Individual age|Pair age|Late pair RMS|
|---|---:|---:|---:|---:|---:|---:|
|R1249|360|218|173|.0161|.0146|.00732|
|Equal norms|0|1332|1879|.0685|.0592|.02171|
|Equal norms|360|695|969|.0239|.0254|.00865|
|Equal norms|720|818|1205|.0289|.0325|.01625|
|Matched bare source|0|992|1037|.1362|.0942|.04117|
|Matched bare source|360|828|852|.1063|.0754|.03777|
|Matched bare source|720|658|691|.0673|.0508|.02873|

At delay 360 the equal-norm first mode reaches 695 ppm, second 328 ppm. Matching bare source reverses the ordering to 79 and 828 ppm. The late odd ordinary age RMS after spacing 360 is .408 and .490 times its delay-zero value respectively, versus .079 for the original clock. A small ordinary error alone would miss the large error in the replacement mode. The raw detector also fails. On h=.5 the corresponding peak pair rates are 956 and 858 ppm. The detailed small age residuals are grid dependent, especially after cancellation. The failure of the fixed delay survives both grids. All signed results (`scores.csv`) · Summary (`summary.csv`)

## Exploratory retuning

After examining those failures we estimated the response periods from the delay-zero sign-odd pair age. Use a Hann periodogram with linear trend removed over 600…3072. The dominant periods are approximately 151 and 412 units. For a single sinusoid of period P, averaging two copies separated by d scales its amplitude by |cos(πd/P)|. This gives .35 and .92 at 360, compared with observed late pair RMS ratios .40 and .92. The first profile has a secondary peak near 112 with about 20% of the amplitude. These periods are finite-window estimates. Diagnostics (`detune.csv`)

We [fixed two new delays](retune.md) before additional runs. Use the first odd half-period multiple allowing the first 352-unit cycle to finish, rounded to an integer. This gives 377 and 618. The forecast (`forecast.csv`) averages the measured unsplit sign-odd errors with a delayed copy, keeping the same magnitude. It uses the previous nonlinear data, unlike an independent first variation. No further tuning was performed.

|Preparation|Delay|Forecast late odd pair ppm|Observed late odd pair ppm|Late pair RMS|Full worst ppm|Full worst age|
|---|---:|---:|---:|---:|---:|---:|
|Equal norms|377|359.12|365.69|.00317|909.56|.02193|
|Matched bare source|618|138.66|137.86|.00161|387.61|.03074|

The late ppm columns use all 32-unit late intervals. The two full columns apply the original all-interval and age tests to each sign, taking the worse value at h=.25. Delay 377 reduces late pair RMS but the first positive and negative pair violations already end at 472.5 and 475.5, before the second prescribed ramp starts at 489. Delay 618 passes all tests for both signs on both grids. Its worst positive-rotation rate is 387.62 ppm or less and maximum absolute age ≤.03160. The raw detector stays below 391 ppm and .03171. The minimum R24 nonneutral fraction is .92378 relative to launch and .93298 relative to current energy. This shows that a different schedule can work for one preparation. It is not a general solution or a uniqueness result.

Late responses (`retuned.csv`) · Signed tests (`retuned_all.csv`) · Independent exhaustive interval enumeration (`verify.csv`)

## Numerical checks and limits

The reference-domain check at h=.5 and delay 360 extends the rest and driven records to 3200. The largest age change is below 10⁻¹². All primary records maintain signal amplitude above .95 of launch, positive sampled phase steps below .311 radians, and relative energy drift below 1.2×10⁻⁷. The retuned checks independently enumerate over 18 million eligible intervals per sign for each detector and mesh. No independent calibration beyond the record was used. Signal checks (`checks.csv`) · Domain checks (`domain.csv`)

These are spherical reduced dynamics with a supplied center path and vacuum law. Changing the second mass also changes the binding scale and internal modes. This test cannot attribute the timing change to mass alone or transfer its numerical delays to the full arithmetic equations.

Run `bash replay.sh` to verify stored inputs and recompute all scores or `SOLVE=1 bash replay.sh` to rebuild the solver and supply missing runs. Replay checks (`replay.log`)

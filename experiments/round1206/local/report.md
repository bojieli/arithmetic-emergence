# R1206 | Two local preparations improve both clocks

At W=12 and the original amplitude, a correction to the initial velocity of **both** clocks brings the worst light and heavy rate errors below 500 ppm. A separate local expansion of the moving data preserves the original rest calibration and also passes. Updating only the moving velocity leaves a large light discrepancy and narrowly fails for the heavy field. All results concern fixed, prescribed motion through T=60.

## Measured transfer

[Prespecified tests](protocol.md) use the completed edge model, B=.95, Ωh=.8, A=.009208151015845567, h=1/32 here, and v=√(B/5). For each graph harmonic separately, invert its own rest phase calibration. For every pair of observations sampled at .125 intervals with proper duration ≥20, compare the calibrated elapsed age to the path duration. The last column is the signed worst difference of the two calibrated rates on a common interval. Each scan covers 45,753 pairs.

|Preparation|Light peak ppm|Heavy peak ppm|Light / heavy RMS ppm|Peak pair gap ppm|
|---|---:|---:|---:|---:|
|Rigid|−1900.58|−586.47|635.40 / 189.81|−2077.25|
|Correct both velocities|−411.81|−45.34|208.06 / 20.51|+382.79|
|Correct moving velocity alone|+1838.32|+509.84|631.47 / 181.52|−2121.45|
|Local expansion on moving slice|+349.86|−94.82|194.87 / 32.37|−370.76|

The velocity correction adjusts for the curvature of the envelope in the frequency relation. It increases initial light energy by .9593% at rest and .7638% in motion. Heavy increases are .3653% and .2917%. The moving-slice expansion changes both initial position and velocity using the original profile and up to three spatial derivatives, leaving rest unchanged. It decreases moving light energy by .4132% and heavy by .1565%. Both constructions require the graph mass, speed, carrier orientation, known envelope and launch coordinates. Neither uses measured moving phases or a stored rest history to prepare the launch. Reading the clock still requires its stationary calibration. [Formulas](methods.md) · Rates (`rates.csv`) · Pair gaps (`pairs.csv`) · Initial costs (`fields.csv`)

## Transfer limits

The following rows change width or amplitude, holding speed and correction formulas fixed. Each entry is the largest absolute rate discrepancy with sign retained, in ppm, at h=1/16. The two numbers in a cell refer to light and heavy.

|W|Amplitude|Rigid|Correct both velocities|Moving-slice expansion|
|---:|---:|---:|---:|---:|
|8|A|−2673 / −1336|−1593 / −281|−1142 / +209|
|12|A|−1903 / −591|−414 / −50|+348 / −100|
|18|A|−952 / −434|−47 / −194|−115 / −213|
|24|A|−665 / −519|−136 / −379|−171 / −384|
|12|A/64|−1909 / +587|−420 / +53|+354 / +52|
|12|4A|−2169 / −1532|−465 / −1174|−439 / −1266|

The narrowest light packet and the strong heavy packet exceed tolerance even after correction. At W=24 the heavy moving-slice RMS is slightly worse than rigid, 300.95 versus 299.17 ppm, despite a lower peak. The linear large-width scaling cannot be extrapolated through finite nonlinear evolution without checking. The periodic box has half-length 160. For W=24 the boundary is only 6.67 initial widths away, and retention here is measured within ±2W.

## Predictions and checks

The linear continuum calculation (`free.csv`) confirms the expected change from W⁻² to W⁻⁴ for both corrections. At W=12 the predicted weak peaks for corrected velocities are −417.389 and +59.951 ppm. The 1/64 amplitude runs, extrapolating each indicated age in h² before taking the peak, give −417.386 and +59.938. The corresponding moving-slice calculation gives +356.817 and +58.070 versus +356.816 and +58.075 measured. A first version of the free velocity quadrature used the lab wave-number offset in place of the rest-coordinate offset. We corrected this transform to match the [registered formula](protocol.md) and checked the resulting signals against an independent periodic Fourier sum. The frozen field launches already used the correct derivative.

At W=12 and A the corrected peak errors show spatial convergence orders 2.000–2.002 over h=1/8,1/16,1/32. The moving-only heavy control switches extrema, so a signed peak order is uninformative. At h=1/8 halving dt changes the corrected peaks by less than .0008 ppm, and removing the edges changes them by less than .0018 ppm. At h=1/16 doubling the read frequency (`cadence.csv`) changes the corrected peaks by less than .08 ppm. All 150 recorded launches have total-energy drift below 6.8×10⁻¹⁰, aperture energy fraction above .768, and minimum observed relative carrier magnitude above .653. All phase steps are positive and below .087 rad. Checks (`check.log`) · [Replay](replay.sh)

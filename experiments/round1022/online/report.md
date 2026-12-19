# R1022 · A recovered pulse does not guarantee accurate elapsed time

**One local clock recovered a new chirped incident scalar to within .031% RMS of peak amplitude without exposure timestamps.** This enables a good estimate of elapsed simulation time during exposure. It fails the 100-microtime test for accumulated age on all R1008 panels, including the ones where every pulse estimate is within 1% of peak.

## Causal readout

Use the 125 simultaneous channels at one center. A launch projection of the k2 complex vector gives oriented phase, unwrapped in observation order. A separate, previously recorded isolated trajectory maps phase to nominal age A and to six isolated features. Subtract these matched values from the scalar mean and five normalized R939 shapes. Normalize the mean deviation by the total reference scalar including vacuum. The resulting six-vector x contains local information about the incident field and the clock's own response.

The estimator starts from the fractional mean deviation and adds a ridge prediction using x now and differences x(A)−x(A−d) with d=1,2,4,8,16,32,64,128. Lag queries linearly interpolate already observed points on the A axis, with the first observation supplying missing history. Phase must increase. Extending a prefix of 100 readings left the corresponding predictions unchanged within 10⁻¹⁰. The detector receives observation order and contemporaneous channels. It has no exposed timestamps, time gaps, pulse parameters or other sign. Assumptions include launch orientation, known species, matching isolation including its elapsed-time scale, a smooth monotone phase clock, and sufficiently frequent sampling to resolve winding. It gives no scale-free derivation of time.

[R1017 data](../../round1017/shape/report.md) supply signed training pulses, with no R1008 or chirp in training. Train on regular and irregular schedules and minimize prediction RMS in grouped waveform validation. Species-specific ridge with λ=10⁻⁶ won at .1995% of peak. The current-only pooled fit reached .6079%. The design and coefficients (`freeze.sha256`) were fixed before the new pulse was simulated. Earlier R1008 aggregate age outcomes were known. The first draft of the waveform scorer measured differences from the local mean. Its output was discarded and replaced with comparisons to the true nominal signal using retained evaluation times.

## Waveform quality

The novel spherical chirp uses H proportional to sin⁶(πx) sin(2π(3x+12x²)) on x=(t−200)/1400 within [0,1], with b=H′ normalized to peak .0031655. The R1002 radial solver uses h=1 and step 1/16. Empty-center propagation differs from nominal b by .00140% RMS of peak, maximum .00548%. W/M/P have restored scalar means. R1008 uses W/P with restored and stripped means. Both signs are evaluated separately.

|Test|Dense|Random 1–4|Coherent 1–4|Fixed gap 5|Worst p99|
|---|---:|---:|---:|---:|---:|
|New chirp|.0280|.0303|.0277|.0300|.119|
|R1008 restored|.1534|.1542|.1454|.1428|.406|
|R1008 stripped|.1983|.2010|.1954|.1935|.515|
|R1008 restored, half amplitude|.1529|.1538|.1445|.1422|.405|
|R1008 stripped, half amplitude|.1978|.2008|.1945|.1928|.515|

Entries are worst per-history RMS percentage of launch peak over retained samples. The final column gives worst 99th percentile absolute error in the same units. All pass the 1% and 3% targets. Dense stripped R1008 gives 4.39% RMS for the normalized mean alone and 1.09% current-only. With random gaps treating sample number as time instead gives 230% RMS on that preparation. At ten-unit spacing all runs alias and are rejected. Scores (`scores.txt`) and individual records (`all.csv`).

### Fractional sampling and noise

I reran R1008 with every integration step observable, retaining only events separated by independent random gaps 8–88 steps (.5–5.5 units), ten seeds per clock and sign. With an isolated table sampled every whole unit, interpolation of steep phase dependence fails. Worst RMS reached 1.58% restored and 4.01% stripped, including large outliers near calibration edges. Merely interpolating the exposed records also introduces errors. The primary fractional check instead uses actual samples and a matching dense isolated orbit at dt=1/16, with no change to the estimator weights.

Worst no-noise RMS falls to .159% restored and .209% stripped. Worst p99 is .584%, and peak error below .934%. Adding independent zero-mean normal noise to each observed real channel with SD 10⁻⁵ yields worst RMS .592%. At SD 10⁻⁴ W exceeds 5% RMS. These tests assume a noiseless isolated reference. Whole-unit calibration (`fractional.txt`), dense calibration (`accurate.txt`), interpolated sample control (`extras.txt`).

## Accumulation test

The [secondary protocol](ages.md) explicitly separates two quantities. The object supplies raw A through the isolated phase inverse. For a hypothetical point clock dA=(1+b)dt, estimate elapsed simulation coordinate time by integrating 1/(1+b̂) against dA with causal trapezoids. A separate oracle substitutes the true incident b while using the same measured A. The inferred point-age excess is A−A₀ minus estimated elapsed time. Its evaluator target is H(t), the known incident primitive. A finite clock can depart from this relation. The zero-area pulses give H=0 after clearance.

Results are RMS across individual polarities, species and schedules in microtime (10⁻⁶ simulation units). Active denotes samples 200–1600. Late denotes the mean error at retained samples in 2096–2176. Final uses the last actual observation at or before 2184. Fractional panels include 40 histories each. No pairing removes even shifts.

|Input|Active raw|Active online|Late raw|Late online|Late oracle|Final online|Worst final online|
|---|---:|---:|---:|---:|---:|---:|---:|
|Chirp dense|15442.09|146.34|99.84|67.00|104.53|59.87|97.00|
|Chirp random|15860.65|155.36|99.65|82.88|125.11|80.13|125.11|
|Chirp coherent|16404.06|169.49|99.89|107.05|131.02|101.77|155.55|
|R1008 restored dense|31394.39|421.16|591.27|531.94|581.67|949.86|1858.40|
|R1008 stripped dense|31394.29|449.90|618.71|592.56|609.12|814.38|1571.88|
|R1008 restored fractional|31159.01|1075.48|590.19|1710.67|1637.73|1975.43|5405.39|
|R1008 stripped fractional|31158.28|1080.92|618.21|1763.05|1645.32|2013.83|5830.30|

The dense chirp's largest late error is 104.84 despite all final errors below 100. For restored R1008 fractional sampling only 3 of 40 late and 2 of 40 final estimates fall within 100. Adding noise with channel SD 10⁻⁵ raises fractional restored late RMS from 1711 to 2136 and at 10⁻⁴ to 10090. Even with the true b, irregular quadrature and the clock's own phase deviations remain. On restored dense R1008, the inferred point-age excess error is 219.50 late RMS and 118.89 active RMS. The corresponding fractional values are 1645.67 and 956.54. Full elapsed-time audit (`time.txt`).

### How much is quadrature?

As a post-test sensitivity check, integrate the degree-four interpolating polynomial through the current and preceding four samples over the most recent interval, falling back to trapezoids for the first three. This is still causal, with no additional exposure timestamps. The five observations can be unevenly spaced in A. Results (`time_q.txt`) show why the integration rule matters.

|R1008 fractional panel|Late trapezoid|Late degree four|Late oracle degree four|Final degree four|
|---|---:|---:|---:|---:|
|Restored, clean|1710.67|511.07|583.71|803.59|
|Stripped, clean|1763.05|650.47|610.98|824.09|
|Restored, noise SD 10⁻⁵|2136.00|1937.31|573.27|2060.61|
|Stripped, noise SD 10⁻⁵|2218.75|2016.13|601.37|2070.67|

With clean samples, a large share of the additional cost of irregular schedules is quadrature. Even after reducing that cost, the absolute elapsed-time residual stays comparable to the original finite-clock bias. A lower error than the oracle in some rows can arise from cancellation between waveform error and clock error. Accurate scalar measurements improve elapsed-time inference during the pulse, but they do not generally remove accumulated age bias.

Run `bash round1022/online/replay.sh` to rescore or add `all` to repeat the CPU simulations. The compact archive is under 2 MB. Original fit freeze (`freeze.sha256`) and final scores (`results.sha256`) separate the original waveform trial from the secondary fractional and elapsed-time tests.

# A detector with seven nearby sensors

A global peak search at every frame could hide the cost of following a traveling core. The [restricted test](local.md) gives a detector only the complex fundamental on seven axial grid sites nearest its present position, recorded five frames earlier. The farthest sample is at most 4.375 units away. It fits log intensity to a parabola at those sites, compares the inferred peak to its past position and updates the position. There is no input speed or spatial profile. Every step has magnitude at most .75. An internal controller uses both an integrated velocity and a proportional correction.

A phase reading requires a separate timing choice. To interpolate the field around the detector's **earlier** position, wait 20 frames. The maximum possible displacement of the detector plus sensor offset is 15+4.375<20. All requests are inside the assumed unit cone. Waiting five frames would have been too short for this query on the moving cases. Alternatively a five-frame reading may use the field at the detector's **present** position five frames ago. This samples a different path. Both variants are evaluated at common field times 200–880. The steering and matched detector receive no future samples. The network supplies observations, a clock, and storage at the sensors. It assumes communication from distributed sensors, no measurement noise, fixed time steps, external interpolation and no detector backreaction.

The initial controller was a failed distance test. Its maximum deviation from the actual peak was 4.42–4.59 in the three uncontracted native kicks, above the four-unit limit. The [linearized update](stable.md) has spectral radius 1.059, sufficient for errors to grow even for constant motion. Choosing gains with spectral radius .946 was a subsequent repair. Both sets of scores are retained.

|Base runs|Maximum distance after repair|Reference ppm|20-frame local ppm|5-frame shifted ppm|
|---|---:|---:|---:|---:|
|MA|.055|−148.73|−148.72|−149.41|
|PB|.140|−46.99|−46.99|−46.76|
|WC|.018|+340.24|+340.22|+336.93|
|PD|.495|+781.81|+781.53|+823.53|
|MD|.082|+506.94|+506.93|+516.77|

Across the fifteen base pairs, the 20-frame local readout changed no timing classifications and differed from the global estimate by less than .28 ppm. The largest post-repair positional error was .495. The five-frame shifted readout also preserved every classification at this grid, but PD differed from the global result by nearly 42 ppm. In the MD case the original reference on this shorter interval is +507 ppm, versus +455 on the full 200–900 window. The decision changes even before changing the receiver. Original feedback (`local.csv`) · Repaired feedback (`stable.csv`)

These tests show that the two counterexamples can be read with a bounded-range, delayed sensor arrangement in the specified field. This result presumes spatial communication within the stipulated speed limit. It does not construct the detector from the same field.

## Noisy receivers

In a separate [sensitivity test](noise.md), each request to seven local sites incurred independent Gaussian errors on each real and imaginary fundamental component. Steering and phase readouts used independent noise. The same 32 underlying draws were rescaled across σ levels. Noise perturbed no field and the two launches had independent draws.

|Diluted W|Timing passes / 32|Tracks within 4 units / 32|Maximum position error|
|---|---:|---:|---:|
|σ=10⁻⁷|32|32|.20|
|σ=10⁻⁶|32|32|1.81|
|σ=10⁻⁵|32|1|8.27|
|σ=10⁻⁴|0|0|287.12|

At σ=10⁻⁵ a detector could read a usable phase even as its tracking drifted by more than four units. The weak packet had spread enough for the phase signal to extend beyond that distance. At σ=10⁻⁴, the ordinary uncontracted WA still passed in all draws but the weak diluted packet WC lost its usable signal in every draw. These are absolute detector noise floors. The amplitude reduction changes the relative noise, in addition to the different spatial spread. The full table (`noise.csv`) gives all fifteen base-grid cases and separates the two pass criteria. Each row measures readout sensitivity on fixed trajectories. Independent detector draws are not new matter preparations.

## Local spread versus timing

A [retrospective detector](broadening.md) uses spatial curvature to distinguish packets retaining energy from the diluted counterexamples. Fit log of summed intensity to a quadratic across the same seven sites. For an amplitude Gaussian exp(−x²/(2L²)), the negative quadratic coefficient estimates 1/L². Compare its median in 700–880 to that in 0–50. Declare substantial broadening if the ratio drops below one quarter in either trajectory, a doubling of estimated local width, or the median curvature loses its sign. This statistic needs no absolute amplitude scale, reference speed, global energy density or phase.

In the noiseless WC pair the ratios were .086 at rest and .133 in motion. Every localized pair had both ratios above .99, and the strongest diluted P and M readings were below .044. The observed classifications (`curvature.csv`) match the energy-aperture classes on all fifteen launches at both 500–680 and 700–880. They also match in all 480 noisy paired readings at σ=10⁻⁵ across these fifteen fixed trajectories. At σ=10⁻⁴, six of 32 WC draws on the noisy track were misclassified in the late window, versus two of 32 under independently drawn receiver noise along the nominal track. These results were obtained with the primary labels already known. Different unresolved tails, shapes or multiple cores could readily change the relation between local curvature and energy in a sphere.

# R1215 | Does post-release agreement require nonlinear interaction?

**No.** Two independent linear massive waves, driven by the same prescribed potential and read at their joint energy center, pass the R1211 post-release test. At W=12 both drive profiles pass on all 17,955 qualifying intervals through time 208 and all 318,003 through 360. The nonlinear model changes the measured results substantially at full amplitude and retains more energy near the detector. The pass alone does not identify a bound composite, an interaction between clocks or a mechanism for selecting a common propagation speed.

This [prespecified comparison](protocol.md) follows inspection of the [R1211 results](../../round1211/together/report.md), including their small amplitude controls. The new solver evolves only the two complex linear modes. B=.95 and a common factor multiplying both squared masses are supplied. The detector is a global energy centroid. Each phase has its own stationary calibration, and the force is removed at t=128. All errors use the same pair of lab endpoints, with reference duration ≥32 computed along the measured trajectory. Both readings and their difference must be within 500 ppm. Overlapping intervals are correlated.

## Direct comparison

The table gives signed errors of largest magnitude in ppm at h=1/16, dt=h/4. Every listed case passes. Speed is in units of √B. Retention is the lowest energy fraction inside ±24 of the shared center after release in the stated window.

|Drive|Model|Through|Speed|Light|Heavy|Heavy minus light|Retention|
|---|---|---:|---:|---:|---:|---:|---:|
|Linear profile|Decoupled|208|.22951|−307.19|−255.66|−68.19|.741|
|Linear profile|R1211|208|.22632|−172.60|−142.80|−102.21|.746|
|Squared profile|Decoupled|208|.22778|−126.51|−99.97|−44.52|.758|
|Squared profile|R1211|208|.22459|+76.32|−40.80|−50.36|.762|
|Linear profile|Decoupled|360|.22951|−307.19|−255.66|−73.41|.527|
|Linear profile|R1211|360|.22632|−172.60|−142.80|−102.21|.575|
|Squared profile|Decoupled|360|.22778|−126.51|−99.97|−44.52|.546|
|Squared profile|R1211|360|.22459|−142.05|−148.25|−59.74|.594|

The linear profile gives elapsed path time 77.86450, versus indicated ages 77.84913 and 77.85026 in the decoupled model. R1211 gave 77.92431, 77.92036 and 77.91906. The trajectories themselves change. At h=1/8 over the first release window, the largest difference between the nonlinear and linear rates on **the same endpoints**, across both clocks and their gap, falls from 242.29 to 22.80 to 3.77 ppm as amplitude is scaled from 1 to 1/4 to 1/16. The squared profile gives 110.26, 9.03 and 1.45 ppm. This compares each trajectory with its own proper duration. The force and physical common speed remain identical.

Linear results (`scores.csv`) · R1211 extended results (`../../round1211/together/long.csv`) · Common endpoint comparisons (`comparison.csv`)

## Finite width

These are the largest absolute errors across both readings and their gap, through t=360 at h=1/16. Bold entries fail either the 500 ppm timing or .5 retention benchmark.

|Initial W|Linear profile, ppm|Minimum retained|Squared profile, ppm|Minimum retained|
|---|---:|---:|---:|---:|
|6|79.7|**.288**|85.5|**.298**|
|8|121.0|**.379**|62.0|**.392**|
|12|307.2|.527|126.5|.546|
|16|480.4|.618|201.4|.647|
|24|**573.5**|.660|257.9|.710|
|36|**870.0**|.564|460.3|.638|
|48|**1477.4**|**.429**|**1417.1**|.501|

Narrow packets disperse. W=6 times accurately but loses the localization test even by t=208. For W=24 the linear drive fails timing by t=208 with .752 of the energy still near the center. W=36 passes both drives through t=208 but fails the linear profile over the longer period. The aperture choice matters. At W=48 the wider ±2W aperture retains over .97 of each packet through 360, yet timing fails for both. Increasing W narrows the initial spectrum, while a wider launch samples more variation in the pulse. The released spectrum and phase depend on both effects. Width panel, both grids (`width.csv`)

## Why the residual is small but measurable

For a free plane wave whose rapidity is close to that of the detector, the normalized observed frequency differs from one by the hyperbolic cosine of the rapidity difference minus one. That error is quadratic near zero. A real packet includes many wave numbers. The following [secondary calculation](dispersion.md) uses the measured release spectrum from the decoupled model, evaluating both signs of frequency separately on the same path. The table gives signed peak ppm through 208 at W=12, h=1/16 for the linear drive.

|Signal used in both moving and rest calibration|Light|Heavy|Gap|
|---|---:|---:|---:|
|One plane wave at mean forward wave number|+3.65|+5.92|+2.27|
|Full forward spectrum, frequency linearized about mean|+13.09|+12.26|−1.31|
|Same, quadratic frequency expansion|−249.50|−245.93|−19.33|
|Same, fourth-order frequency expansion|−279.38|−253.76|+25.62|
|Exact lattice dispersion, forward only|−278.42|−253.51|+24.91|
|Exact lattice dispersion, both signs|−307.19|−255.66|−68.19|

The dispersion curvature explains most of the forward-only discrepancy. The backward frequency contributions carry just 6.43×10⁻⁵ and 9.74×10⁻⁶ of the respective released mode energies. Nevertheless, filtering only the moving signals changes the peaks to −808.78 and −428.26 ppm with gap −659.29. Filtering only the resting signals gives −805.48, −423.39 and +719.23. Replacing only the moving phases by ideal monochromatic clocks at the detector speed, while keeping the measured finite-width rest calibration, gives −3661 and −2663 ppm. Matched calibration matters. These diagnostics alter the signals computationally and do not describe new physical launches.

Frequency decomposition (`spectra.csv`) · Frequency controls (`controls.csv`) · Dispersion approximations (`dispersion.csv`) · [Derivation](methods.md)

## Numerical checks

At W=12 the largest peak change is 3.51 ppm between h=1/4 and 1/8 and .88 ppm or less between 1/8 and 1/16. Halving the timestep at h=1/8 changes peaks by less than .007 ppm. All width decisions agree across the two finer meshes. Continuous-time lattice Fourier reconstruction changes the W=12 fine-grid peaks by less than .0015 ppm. The primary runs have maximum energy-minus-work residual below 4×10⁻⁸ relative to launch. The measured energy center after release stays within 2.7×10⁻⁵ spatial units of its straight extrapolation using release momentum. Checks (`verify.log`) · [Replay](replay.sh)

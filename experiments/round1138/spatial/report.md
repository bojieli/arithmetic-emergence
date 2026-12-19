# R1138 | Halving the spatial interval of the wide k=2 clock

**The nominal speed-.3 clock still passes at 500 ppm.** On the finer mesh its worst interval reaches +448.75 ppm, up from +404.07. Across matched pairs individual errors shift by up to 140.78 ppm. The largest error mainly reflects one early, off-center event. The timing result varies even between nearby comoving sensors within the same field.

## Same physical preparation

Both [R1128](../../round1128/width/protocol.md) and this [spatial repeat](protocol.md) use W=70, dt=.05, the same undamped domain and a ρ=10 sensor. Reference and moving traces are refined together. Each pair is scored on 12,263,628 pairs of integer events between 2000 and 8000 spanning at least 1,000 nominal proper units. Sensor positions are z=0 at rest and z=.3t in motion.

|Observable|h=1|h=.5|
|---|---:|---:|
|Late median E100 fraction, rest|.60028|.59970|
|Late median E100 fraction, moving|.60887|.60865|
|Chirality hits in each arm|21 of 21|21 of 21|
|Whole interval inverse age, ppm|+8.37|+35.20|
|Same lab slope, ppm|+370.84|+399.76|
|Age-matched slope, ppm|−2.32|+24.45|
|Worst inverse age ≥1000, ppm|+404.07|+448.75|
|Worst inverse age ≥3000, ppm|+128.26|+157.56|
|Worst interval ≥1000|2174–3256|2175–3268|

All late energy medians exceed .5. Both phase traces advance monotonically, with minimum scored amplitudes 4.87 and 3.29 times their launch values on the refined mesh. Median late parasitic q₁/q₂ magnitudes are .01362 at rest and .01247 in motion. Primary logs (`results.log`) · Full measurements (`measurements.csv`) · Rates (`rates.csv`)

The signed comparison (`comparison.log`) ranges from −60.35 to +140.78 ppm with RMS 31.14 ppm at the 1000 cutoff. The maximum shift occurs on 6521–7687. At 3000 the RMS shift is 28.27 ppm. On the original worst pair the fine error is +440.59 ppm, a change of +36.53. Swapping only the rest or moving trajectory and averaging the two orders of substitution attributes +23.97 ppm to the stationary change and +12.55 to the moving one.

For the axial launch, the free spatial stencil predicts an angular-rate increment of 6.58×10⁻⁷. The observed moving shift over the first 100 samples is 6.96×10⁻⁷. On 2000–8000 the shift grows to 3.10×10⁻⁵, and even the rest shift reaches 1.54×10⁻⁵. Correcting only the linear carrier dispersion cannot explain late sensitivity. Two mesh levels do not establish spatial order.

## The first endpoint matters

![Phase-derived age residuals](driver.svg)

At h=1 the age errors at 2174 and 3256 are −.37461 and +.04245 units. Their contributions are +362.94 and +41.13 ppm, so the first endpoint contributes 90%. The analogous contributions at h=.5 are +343.03 and +97.56. If scoring starts at 2500 the maxima fall to 219.32 and 254.67 ppm. These later cuts (`cuts.log`) were examined after seeing the first maximum.

Examining the field at shared comoving time gives a geometrical explanation for much of this excursion. At event 2174 the moving intensity's center of reflection symmetry is displaced by +3.751 units. The rest phase profile is spatially curved, with second derivative −.01865 radians per unit squared near its center. A quadratic approximation predicts −.131 radians. Evaluating the full rest profile at the displaced location predicts −.146 of the measured −.205 radians. At h=.5 the displacement is +3.866, the exact shifted-rest prediction −.154 and the discrepancy −.193 radians. The symmetry estimate uses only intensity.

A radius-40 centroid gives a smaller displacement +2.899 and predicts only −.083 radians on the coarse mesh. Thus a blanket prediction that any intensity-based displacement would explain half of the phase discrepancy fails. Sampling at the reflection center on the moving slice leaves −.035 and −.016 radians on the two grids. These retrospective comoving slices use future samples at positive offsets. They diagnose displacement sensitivity without establishing how an autonomous clock would behave. [Design](driver.md) · Coarse profile checks (`coarse-driver.log`) · Refined checks (`fine-driver.log`)

## Matching the sensor location

The simultaneous axial intensity centroid, evaluated directly each frame and using the actual polygonal age of each detector path, reaches +286.44 ppm on h=1 and +307.34 on h=.5. No interval fails. This requires an extended spatial measurement and assumes regular acquisition.

A different test uses fixed comoving positions Z. Both launches use the same comoving offset, with the prescribed moving carrier phase alignment. Among the 17 integer offsets −8…+8, exactly Z=0 through +4 pass every 1000-unit interval on each grid. At Z=−1 the maximum is +622.65 ppm on h=1 and +676.76 on h=.5 despite strong signal. Some farther negative offsets have non-monotone phase or inadequate amplitude. They remain in the complete table (`offset.csv`), including a second initialization convention. The nominal-path pass does not imply a location-independent phase clock.

## Checks and replay

[Methods](methods.md) describe preflight, array bounds, compiled instruction checks, independent energy quadrature and local replay. The two archived (`archive.sha256`) reduced trajectories were verified against the discrete launch energies to relative error below 2×10⁻¹². Both raw file sizes (`cloudml.archive`) and moving archive (`cloudml2.archive`) match 914,856,416 bytes. Raw histories remain in volatile shared storage. Verification (`checks.log`) confirmed both nominal and matched-offset interval extrema using independent prefix inequalities.

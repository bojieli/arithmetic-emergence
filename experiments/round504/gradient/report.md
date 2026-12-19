# R504 · Relative rotation controls timing spread

**Reversing one clock's internal rotation suppresses most of the phase-dependent timing discrepancy.** A smaller mean offset persists. Correcting the initial field gradient does little. The contrast separates two effects in the mixed pair. It does not identify a unique physical mechanism.

## Comparison

Run D=220 T=1100 with the R496 free fall, retarded scalar and kinetic prediction, 25-component orig cylinder and R502 additional profiles. A=.394591845, B=.407, C=.38798 and D=.3894. No imposed velocity or force. Measure at the instantaneous intensity centroid with 40-unit half aperture over 900–1100. Residuals below are measured minus predicted in ppm of the isolated phase slope, h=2 dt=.1. The first letter indicates receiver. Means and population SD cover all five right-clock translations, a finite symmetry orbit rather than random samples. For AA use the left receiver.

| Receiver and partner | ordinary mean ± SD | gradient mean ± SD | reversed mean ± SD |
|---|---:|---:|---:|
| AB | −4.43 ± 12.78 | −4.50 ± 12.72 | −4.52 ± .60 |
| CB | −5.30 ± 24.55 | −5.38 ± 24.52 | −5.42 ± .57 |
| DB | −6.20 ± 19.65 | −6.28 ± 19.62 | −6.23 ± .62 |
| BA | +9.59 ± 1.12 | +9.56 ± 1.11 | +9.59 ± .045 |
| BC | +13.63 ± 1.29 | +13.69 ± 1.26 | +13.64 ± .038 |
| BD | +12.68 ± 1.06 | +12.73 ± 1.02 | +12.68 ± .040 |
| AA | −3.97 ± .48 | −4.09 ± .32 | −3.97 ± .024 |

R499's spatial-gradient correction changes AB by −.070 ppm on average, −.069 at dt=.05 and −.070 at h=1.5. The alternate taper changes the ordinary mean by −.101 ppm. These are small reproducible changes, with no consistent improvement in absolute residual. A surviving spread remains much larger than the change in the mean.

The reversal test was added after observing the ordinary translation dependence. Apply the internal reflection z→−z on the right clock before its translation to both initial arrays, leaving the scalar and the field law unchanged. Conjugate the right readout before measuring phase or its gradient. Isolated A and B showed relative L2 discrepancy below 2e−13 from the ordinary W after conjugation. Across mixed pairs the SD of the compact receiver falls by at least 95%, while the shift of the mean stays below .13 ppm. For AB, CB, DB the first Fourier harmonic with respect to translation has amplitudes 17.33, 34.36, 27.46 ppm and drops to .81, .77, .86. This is a harmonic of the shift index. It does not alone locate the interaction or establish nonlinear phase locking. Initial overlapping radiation can share this symmetry.

## Resolution and remaining error

At dt=.05 ordinary AB gives −2.00 ± 13.98 versus reversed −2.09 ± .60, with kinetic term −209.4 ppm. BA gives +12.63 ± 1.15 versus +12.63 ± .041, with kinetic term −538.5 ppm. Thus the phase-averaged kinetic ratios are 1.0097 and .9766. Reducing h from 2 to 1.5 at dt=.1 shifts AB and BA ordinary means by −.098 and +.087 ppm. The timestep dominates this spacing sensitivity. A 30 or 50 aperture changes the AB ordinary mean by −.68 or +.19 ppm with SD changes below .003 ppm. Replacing a linear isolated phase with the isolated trajectory interpolated at predicted proper time changes dt=.05 AB by −.112 ppm and BA by +.205 ppm. See rephase.txt. These checks support a stable direction-dependent effect and a non-negligible mean offset in B. No exact species-independent prediction follows.

## Replay

105 evolutions on cloudml2 GPUs 1 and 2, including 8 rest and 2 mirrored controls. Start in a fresh directory with the R488 native inputs and these scripts. Run sh build.sh, then sh launch.sh 1 and sh launch.sh 2 on the two free devices, then sh revlaunch.sh for each finished lane. From this local directory sh harvest.sh refreshes the archived results from /public-tools/r504. retarded.csv has 2280 rates for 95 pairs at four windows, two receivers and three apertures. compare.txt summarizes matched contrasts. rescore.py independently reproduces all 760 aperture-40 rates from compact/ to within 1e−14. early.csv is a partial interim table preceding reversal. Extended sectors, lifetime and preparation from disorder remain untested by this comparison.

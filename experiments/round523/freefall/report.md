# R523 · Testing B in free fall after the tidal correction

**The persistent timing offset in B is mostly explained by its deformation.** At nine source and separation combinations, the primary nonlinear tidal calculation removes 90–91.5% of the directly measured excess. A secondary calculation that tracks B's motion in the laboratory frame brings the largest mean error below .067 ppm. The remaining differences have a consistent sign. Numerical and preparation effects still matter at this scale.

## Test

Follow R511's moving-shell measurement and R512's uniform reference control. Use the same 25-component orig axial evolution with B=.407 initially at z=0 and A=.394591845, C=.38798 or D=.3894 at −220, −260 or −300. Launch each scaled by 1−Q_partner/d, with measured R488 charges and no velocities or external forces. Reverse B's internal counter and translate by j=0,±1, conjugating the detector to compare against unreflected B. R504 and R511 motivated reversal because it reduces phase dependence. The comparison to both orientations is repeated on the R509 archive.

Track B using the iteratively recentered axial intensity centroid of its k=2 carrier over ±40. Estimate velocity from a local 41-sample cubic fit. Observe unwrapped carrier phase at the moving center and compute slope differences relative to isolated B, normalized by its isolated slope. For each reception time T in 900–1100, hold the receiver position fixed and measure the incoming scalar by R511's null derivative of the spherical neutral mean times radius, at (T−R,R), R=108. Use 64 polar quadrature nodes. Combine the incoming deviation C and measured speed v into (1+C)√(1−v²)−1, integrate and apply the same slope operator. Then subtract the entire measured-minus-predicted rate from B alone in the constant initial ambient value. This last calibration corrects for timestep-dependent scale errors and approximately subtracts the extended receiver's own contribution at the measurement sphere. It uses no timing fit to pair data.

The primary prediction is the even angular Galerkin response from R523/tide, with the companion monopole and initial separation fixed. Its local freely falling calculation retains ℓ=0,2,4,6, including nonlinear mixing and a regular incoming spherical wave. The first sensitivity calculation adds ℓ=3,5. The second uses ℓ=0…8 and permits B to translate in the initial laboratory frame while prescribing a retarded point partner. The same finite shell is applied to these predictions. R511's BA220 and R509 point residuals were already known. All nine primary forecasts were recorded before direct scoring. The translating model was developed after the BA scores. Its BD300 prediction was explicitly held out.

## Direct result

Late ppm relative to isolated rate at h=2 dt=.05. Entries are means over three translated preparations. The last column is observed minus translating model. Each pair is written receiver then source.

| Pair | Distance | Observed | Even | With odd | Translating | Remaining |
|---|---:|---:|---:|---:|---:|---:|
| BA | 220 | 13.698 | 12.533 | 13.335 | 13.745 | −.047 |
| BA | 260 | 4.361 | 3.979 | 4.173 | 4.415 | −.054 |
| BA | 300 | 1.680 | 1.518 | 1.575 | 1.714 | −.034 |
| BC | 220 | 18.863 | 17.164 | 18.264 | 18.929 | −.066 |
| BC | 260 | 5.942 | 5.431 | 5.694 | 6.007 | −.066 |
| BC | 300 | 2.282 | 2.071 | 2.149 | 2.324 | −.041 |
| BD | 220 | 17.721 | 16.147 | 17.181 | 17.783 | −.062 |
| BD | 260 | 5.598 | 5.116 | 5.364 | 5.661 | −.063 |
| BD | 300 | 2.151 | 1.950 | 2.024 | 2.191 | −.040 |

RMS over the nine means drops from 10.305 ppm to .911 with even modes, .330 with odd modes included, and .054 with translation. All nine primary forecasts meet the larger-of-10%-or-1-ppm criterion. This is approximate transfer, with systematic underprediction at the two lower levels. For BA220 the matched error is 2.54% of the 538 ppm kinetic term before correction and .009% after the translating prediction. Neither the central scalar nor speed is inferred from the timing residual.

## Simultaneity and the shape test

For four additional replay runs use the real field histories to sample a spherical detector at r=20,40,60 around B at t=400…1080. Measure the same internal k=2 component. At each t the instantaneous comoving sphere samples laboratory events at t+γvru, z=X(t)+γru, cylindrical radius r√(1−u²), u the rest-frame cosine to positive z. Use B's measured centroid and velocity, with no fitted Lorentz parameter. Interpolate the carrier after removing its mean phase evolution and restore that phase at each event. Project 64 angles onto Legendre modes. W₂/W₀ denotes the complex shape quadrupole divided by its own angular monopole. The primary shape error is RMS over all times and radii divided by the predicted RMS.

| Pair and distance | Lab samples vs local model | Comoving vs local | Comoving vs translating |
|---|---:|---:|---:|
| BA220 | 221% | .796% | .236% |
| BA300 | 150% | .402% | .068% |
| BC220 | 261% | .929% | .206% |
| BD300 | 169% | .447% | .062% |

The first column deliberately compares events defined by different simultaneity conventions. The translating model also predicts the lab-sampled shape directly. For BA220 its error is .177%. The lab dipole RMS .447 falls to .00182 after comoving sampling, then .00090 after the additional local gradient correction. The latter has negligible effect on the quadrupole. The BA220 uniform control has numerical quadrupole RMS 6.3e−6 versus .0417 in the falling pair. This checks the assumed Lorentz coordinate assignment against the dynamical waveform. It cannot derive the Lorentz rule independently of the imposed continuum dynamics.

![Simultaneity and the clock correction](timing.svg)

## Existing data

All 1080 B-receiver rows in R509 were retained in archived.csv. These use the retarded point prediction, so subtract the corresponding R523/tide prediction without shell correction and match the isolated uniform scale on each window. At aperture 40, dt=.05 on BA, RMS across the three phase-averaged separations falls from 7.941 to .421 ppm in the ordinary orientation for t=900–1100 and 7.942 to .422 ppm reversed. The remaining RMS of the phase SD is .671 ppm ordinary and .024 ppm reversed. At the earlier 450–600, 700–900 and combined 700–1100 windows the ordinary corrected mean RMS values are .190, .244 and .337 ppm. R509's dt=.1 data include C. At that timestep the two late corrected RMS values are .977 and .976 ppm across six cases. The model used for that comparison was computed at dt=.05, and the reference scale controls use the data timestep. A point-source error independent of the tidal correction can remain in these comparisons.

## Numerical checks and interpretation

The 264 primary angular-quadrature shell rows reproduced within 2.1e−11 ppm from independent finite differences and integrated phases. For BA220 shifting the coordinate origin and enlarging the domain relative to R511 changed the reconstructed positions by at most 8e−12, phase by 3e−13 rad and sampled shell means by 5e−16. Varying radius to 100 or 112 changes the broad-clock offsets by up to .224 ppm and the discrepancy with the corresponding even prediction by at most .057 ppm. Changing quadrature count or derivative spacing shifts main estimates by .0002 ppm or less at reported precision. Reducing h=2 to 1.5 at dt=.1 changes the BD220 and BD300 matched measurements by +.0125 and +.0022 ppm.

For matched three-translation means at dt=.025 versus .05 the BA220 observed values are 13.732 versus 13.698 ppm. The discrepancies with the translating prediction at each timestep are −.049 versus −.047 ppm. With one frozen .05 forecast the .025 discrepancy would be −.014 ppm. BD300 observations are 2.155 versus 2.151, with respective discrepancies −.041 and −.040 ppm. The residual survives time-only refinement. R523/tide's BD220 translation model at h=1 changes by −.076 ppm from h=2, comparable to the remaining mismatch. The comparison tests a finite-size explanation within an imposed sector, reference and model. Neither an exact bound on clock universality nor a unique decomposition of errors follows.

## Replay

61 initial GPU runs with nine extra timestep tests and six angular replays, including two angular uniform controls. cloudml2 GPU1. Use R488's four native profiles, build.sh, build_angular.sh. Invoke launch.sh, launch_angular.sh and launch_refine.sh sequentially on a free device. Raw field blocks were reduced in memory. fetch.sh and fetchangles.sh retrieve the saved tracks, phase and angular averages. Local Python scripts use the environment in round417/relational. Run analyze.py, compare.py, transfer.py, verify.py for direct timing, archive.py with and without --odd for R509, angles.py and shape.py for deformation and plot.py to rebuild the SVG. Predictions in ../tide and previous R509/R511 archives are required. scores.csv and checks.txt compare direct runs with the .05 primary and odd forecasts also for other timesteps. transfer.txt uses a translating prediction at each matching timestep where available, with NaN where absent. The optional odd correction to R509 reduces late ordinary dt=.05 corrected mean RMS to .188 ppm, while worsening some earlier windows and the dt=.1 result. The earlier windows overlap.

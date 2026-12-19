# R511 — Direct incoming scalar measurement in a falling clock pair

**A changing incoming monopole cannot explain the phase-dependent residual of the compact clock.** In the ordinary mixed pair, translation of the partner changes the measured scalar term with SD .276 ppm while the remaining clock discrepancy has SD 13.987 ppm. Reversing the partner's internal rotation reduces that residual SD to .602 ppm. A separate broad-clock offset survives reversal. The central measurement requires neither a companion mass nor a trajectory model for the external potential.

## Data and controls

Replayed R504's native A (.394591845) and B (.407) orig profiles in a 25-component axial cylinder, initially separated by 220. Motion starts from the scaled ordinary preparation at rest. The shift j=−2,…,2 translates the partner on the five-state internal counter. Reversal applies the right-hand counter reflection to both Cauchy arrays before translation. The clock phase on the reversed side is conjugated back. Kinematics use the same recentered ±40 aperture, sampling times and velocity filter as R504. A clock's location and velocity enter its own prediction. The other clock's path does not.

R507 showed why the axial samples alone failed. Here the GPU also computes the angularly unresolved neutral field ⟨X−1⟩ on a two-dimensional cylindrical subgrid every unit time from t=760 through 1100. At each T=900,…,1100 evaluate spheres around the *fixed* coordinate x_clock(T). For each sampled time and radius use a cubic interpolator with even reflection on the axis and 16, 32 or 64 Gauss–Legendre polar angles. Exact axial symmetry supplies the azimuthal average. Call the spherical average m(t,r).

The massless wave equation in a source-free shell gives r m=F(t−r)+G(t+r). A regular external field continued through the center has value 2G'(T) there. Therefore

    C(T,r) = [ (∂t+∂r)(r m) ] at t=T−r.

Evaluate the derivative by changing t and r **together** by ±s relative to (T−r,r), keeping x_clock(T) fixed, and combine estimates (4D(s)−D(2s))/3. We use s=1 and check s=2. The operator cancels arbitrary outgoing monopoles including static self tails. It retains all incoming fields, including backscatter. It measures the freely continued incoming neutral deviation, not the full nonlinear field within the receiver. For a source S satisfying (∂tt−Δ)⟨X−1⟩=S one has dC/dr=−r⟨S⟩sphere at fixed T. The variation across r therefore checks residual extended matter as well as numerical errors.

Use radii 52…112 every 4. After inspecting isolated controls choose R=88 for A with bracket 80–96 and R=108 for B with bracket 100–112. These windows are diagnostic choices. B has a much larger tail and requires larger radii. At R=108 the shell approaches the outer tail of A on the facing side. Taking arbitrarily large radii is not justified. The initial 5 ppm target for robustness applies to variations of each prediction, not the absolute agreement of every clock phase.

Compute the measured rate as the slope of phase difference relative to the isolated phase slope. Compare to the same slope applied to the integrated incoming C plus (1+C)(√(1−v²)−1), over t=900…1100. We use the identical weight on both terms. No companion model enters C. We also add back the isolated clock's measured C as a check on residual contamination. That correction is only an estimate since a moving perturbed clock need not have the isolated clock's exterior.

## Results

In ppm of isolated rate, h=2 dt=.05, means and population SDs over the five translations. All runs use the same origin of physical time. This orbit of translations is systematic and does not represent independent noise samples.

| Receiver | Rotation | Measured | Incoming | Kinetic | Residual | Residual after isolated check |
|---|---|---:|---:|---:|---:|---:|
| A | ordinary | −4867.610 | −4657.337 | −209.401 | −.872 ± 13.987 | −.897 |
| A | reversed | −4867.713 | −4657.349 | −209.407 | −.958 ± .602 | −.983 |
| B | ordinary | −7982.305 | −7459.434 | −538.455 | +15.584 ± .398 | +13.271 |
| B | reversed | −7982.306 | −7459.435 | −538.455 | +15.584 ± .029 | +13.271 |

The ordinary A residuals by j are +14.981, +8.869, −21.826, −12.736 and +6.352 ppm. The incoming scalar SD is .276 ppm and the kinetic SD 1.180 ppm. For B, incoming SD is 1.538 ppm and kinetic SD .273 ppm. The B phase-dependent shift is mostly present already in the measured incoming plus kinematic terms. Its phase-independent offset remains. An ordinary-to-reversed comparison changes the A mean by −.086 ppm, much smaller than the change in SD. The direct estimate distinguishes an interaction sensitive to the relative rotation from an error in extrapolating the static partner field. It does not decide between overlap, initial radiation, scattering, tidal responses or nonlinear phase distortions within the extraction radius.

### Numerical sensitivity

For ordinary AB at dt=.05 the largest shift across translations at R=80 or 96 relative to 88 for A was .247 ppm. At R=100 or 112 relative to 108 for B it was 1.717 ppm. Isolated subtraction reduces these to .120 and .266 ppm. Moving from 16 to 64 polar angles or from derivative spacing 2 to 1 changes these late integrated residuals by less than .002 ppm. At smaller radii B has substantial residual matter. Its isolated C at h=2 dt=.1 is −1010 ppm at 52, −31 ppm at 80, −3.8 ppm at 100 and −2.33 ppm at 108. Connecting the measured C to a freely continued signal inside B has correspondingly higher uncertainty.

Halving dt from .1 to .05 at h=2 shifts ordinary A mean from −2.542 to −.872 and B from +13.692 to +15.584 ppm. The A SD rises from 12.793 to 13.987 ppm. Reducing h from 2 to 1.5 at dt=.1 changes A mean by −.107 ppm and B mean by +.003 ppm. The main separation of effects is robust on these controls. The small A mean alone is not resolved as a physical nonzero correction. At h=2 dt=.1, AA j=0 gives −1.779 ppm on both sides. Only j=0 of AA was sampled, as a control.

### What the field comparison adds

As a secondary test compare the point-source predictions in R504. At h=2, dt=.05 its ordinary mean residuals were −2.00 and +12.63 ppm. The measured fields change these residuals by about +1.13 and +2.95 ppm before isolated subtraction. The strong A translation dependence persists. This specifically rules against an inaccurate point-source approximation explaining that dependence in these data. The spherical measurement still shares the receiver trajectory and phase readout with the earlier analysis. It is not a fully independent clock experiment. External waves picked up elsewhere and returning to the clock are included in the measured incoming signal by design.

## Replay

From this directory use ../../round408/clocks/.venv/bin/python with evaluate.py, summarize.py and compare.py. Outputs are result.txt, table.csv, summary.txt and compare.txt. The last script reads R504's archived retarded.csv for the secondary comparison only. Compact files under data/ include the measured shell arrays, receiver path, velocities, phases and maximum raw W replay mismatch.

Remote reproduction requires the four R504 native inputs, including the extra profile paths imported by run.py, in a fresh directory with build.sh, launch.sh, sweep.py, measure.py, score.py, run.py and evolve.cu. launch.sh selects GPU1 and assumes the device is assigned. The temporary scratch.npy and the per-job axial scratch file are removed only after the derived file is produced. The sibling ../r504 directory supplies historical W for the replay check if available. The reference code and initial data are shared with R504. The added shell kernel reads the same synchronized output field without altering the step. fetch.sh retrieves completed results from the archived working directory. 

## Completion audit

All 38 jobs completed. The 37 with an R504 archive available had exactly zero maximum absolute W difference in the replay check. The extra AA h=1.5 dt=.1 j=0 had no archived comparison and yielded −1.936 ppm residual, within .16 ppm of h=2. The h=1.5 dt=.1 reversed A SD was .596 ppm vs .596 at h=2. Total remote directory size after completion was 28 MB. GPU1 was released. The A frequency and the B frequency are the R466 values .394591845 and .407. All signed residuals here use the convention measured minus predicted.

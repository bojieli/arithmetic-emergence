# R512 · B clock at the center of a symmetric triple

B stays at rest between two identical outer clocks. The measured phase residual at D220 is nearly four times the one-partner offset in R511. This favors a second-order tidal response over a contribution proportional to the number of companions or a velocity measurement error.

## Geometry and predictions

At t=0 set the two outer centers to ±D and place B exactly at zero, at rest. Use R488 native B=.407, A=.394591845 and C=.38798 in the 25-component orig axial field. Set central scale 1−2Q/D, outer scales 1−(Q_B+Q/2)/D with Q the isolated exterior charge of the outer profile. Q_A=1.45258993, Q_C=1.67453551, Q_B=.90859257. No pinning or kicks. Identical initial data at either end ensure physical reflection symmetry even if both outer clocks reverse their internal rotation. As a result the B phase is measured at a fixed point. Kinematic and centroid corrections vanish.

R511 measured a +13.27 ppm B-receiver residual after isolated subtraction. Before launching, R512 registered zero from a motion artifact, +26.54 ppm if proportional to companion count and +53.08 ppm if proportional to the squared tidal field. The expanded static exterior near the center has leading anisotropy −2Q r²P₂(cos θ)/D³. The dipole cancels. A pure first-order angular quadrupole has no regular central value. The square has a monopole with weight 1/5. This makes a second-order response plausible and predicts a factor of four relative to one companion at equal separation. The orbit histories differ, which limits that simple estimate. For quantitative tests R511/tide separately computed the response to the time-dependent multipoles. Its predictions for additional D300 ABA and D220 CBC cases were frozen before those evolutions.

## Measurement and controls

Use R511's incoming monopole C at radius 108, 64 angular nodes, fourth-order null derivative with unit spacing. At fixed central reception T evaluate m at radius R+s and time T−R+s, then differentiate (R+s)m with respect to s. A first port incorrectly doubled the time offset. A source-only run showed a 45 ppm mismatch against the direct center. All such scores were discarded and every run restarted. Only corrected files are archived here.

Let M denote the slope of the central counter-2 phase minus the isolated B slope, divided by the isolated slope. G is the same linear slope operator applied to the integrated incoming neutral deviation. Use t=900…1100. The raw residual is M−G. The isolated check adds G from B alone at unit scale, removing residual self-field at the finite shell approximately. The matched uniform result subtracts the entire M−G measured for B alone in constant background 1−2Q/D. This calibrates numerical scaling errors and estimates the shell bias at the launch scale. Its limitations include possible self-field changes during later deformation and overlap near the extraction sphere. Source-only controls omit B and compare the measured neutral center against G, with no clock readout.

## Timing results

All values in ppm relative to the isolated phase rate. Internal reversal here is applied to both outer clocks. Means over all five equal outer shifts for the first three rows, over j=0,±1 in the two held-out tests. SD describes the finite set of translations. All h=2 dt=.05.

| Triple | D | Rotation | Raw | Isolated | Uniform ± SD | R100–112 variation of uniform |
|---|---:|---|---:|---:|---:|---:|
| ABA | 220 | ordinary | 53.824 | 51.511 | 52.438 ± .824 | .531 |
| ABA | 220 | reversed | 53.823 | 51.510 | 52.437 ± .055 | .531 |
| ABA | 260 | reversed | 19.219 | 16.905 | 17.685 ± .003 | .170 |
| ABA | 300 | reversed | 8.714 | 6.401 | 7.062 ± .006 | .066 |
| CBC | 220 | reversed | 72.614 | 70.300 | 71.331 ± .014 | .742 |

The first two isolated-subtracted means are about 3.88 times the one-partner value. The uniform-calibrated D220 reversed j=0 result changes from 51.858 to 52.361 on halving dt from .1 to .05 at h=2. At dt=.1, reducing h from 2 to 1.5 gives 51.858. The uncalibrated uniform clock's numerical scale error falls from −4.69 to −1.07 ppm with timestep. At dt=.1 the two held-out calibrated scores are 6.932 and 70.728. Source-only estimates at R108 reproduce the directly measured center to .002 ppm. Varying angular quadrature or null derivative spacing shifts all calibrated estimates by less than .001 ppm. These bounds characterize discretization within this test, without bounding all modeling error.

The primary blind R511/tide perturbative predictions were +6.74 and +66.43 for ABA D300 and CBC D220. Both satisfy the registered larger-of-10%-or-2-ppm criterion. The CBC discrepancy of 4.90 ppm is much larger than the shell and timestep variations. The secondary nonlinear predictions, provided after the first two ABA scores and before reading the held-out results, were +7.00 and +70.49. After seeing the scores, R511/tide/shellcompare.txt further applied the identical finite-shell estimator to its nonlinear solution. Its maximum mismatch across four reversed averages at R100,108,112 was .100 ppm. The post hoc calculation tests consistency.

## Shape and limitations

In separate GPU replays, project the complex k=2 carrier at internal x=0 onto Legendre modes and compute W₂/W₀. The subscripts here are angular degrees. Compare the entire complex trajectory at radii 20, 40 and 60 over t=400–1100. No fit to the observed amplitude or phase. Relative RMS divides by the predicted norm. Perturbative errors are 7.90%, 4.63%, 2.96% and 9.08% for reversed ABA at 220,260,300 and CBC at 220. All pass the registered 10% criterion. A simpler axis-to-equator proxy mixes in higher harmonics and misses by 10.3% at ABA 220 and 11.7% at CBC 220. The uniform control gives a spurious quadrupole of only 6e−6 RMS at D220, versus .0814 for the triple. The nonlinear angular model reduces the respective errors to .264%, .126%, .066% and .173%. Higher multipoles agree less well. Relative to measured power amplitude, degree 4 mismatches span 2.8–5.2% and degree 6 mismatches 25–74%.

![Measured deformation and independent predictions](deformation.svg)

The center test isolates a tidal response in one sector and one prepared clock. It does not prove that the same correction exhausts errors of translating clocks, establish stability in the larger internal space, or remove the need to specify which physical readout defines a clock.

## Replay

35 direct and 8 angular initial evolutions plus 18 direct and 2 angular held-out evolutions. Inputs from R488, CUDA GPU1 on cloudml2. Use the files in this directory to build both binaries via build.sh and build_angular.sh and run launch.sh then launch_angular.sh after each previous driver ends. held/ uses the same binaries, with its own scripts and extra axial margin. The directory names, including the separate held/ paths for CBC, are significant. fetch.sh and fetchangles.sh refresh compact traces and scores in both directories. Recompute locally with analyze.py, summarize.py, angles.py, verify.py, and visualize.py in the main directory. R511/tide supplies the independently saved predictions. verify.py independently reconstructs 960 shell residuals to 4e−11 ppm and checks the direct and angular center phase to 6e−14 rad. Results are in checks.txt, angles.txt, model.txt, and the held/ equivalents.

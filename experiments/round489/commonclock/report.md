# R489 — Separating a rotating carrier from a changing shape

At the R483 reference preparation **about 23% of the terminal adaptive phase error is geometric** with the initial-ray closure below. Most of the accumulated drift survives removal of this part. Its fraction varies strongly with preparation. A corrected local vector clock that passes the 3D reference fails other frequencies and the longer radial holdout.

## Definition and control

Let u be the normalized 25-component counter-2 complex vector at each sample, evaluated at r=1 in the radial runs and the center in the 3D runs. Write q_j=u₀†u_j and z_j=u_j†u_{j+1}. The adaptive phase accumulates arg z; the initial-ray carrier unwraps arg q. Their difference is the sum of triangle phases arg(q_j z_j conjugate(q_{j+1})). These are gauge-invariant under independent phase changes of individual samples. Their sum closes the sampled projective path back to the initial ray. It can change under a different closure or phase convention for an open path. The residual labeled carrier is not a uniquely determined dynamical phase.

A random rephasing test changed the summed geometric phase by less than 1e−8 rad and the two summands reproduced adaptive phase within 1e−7. Calibration subtracts each readout's pre-event best fit line using R483 3000–9000 and cubic 0–1000, right endpoint excluded. Identical linear subtraction preserves additivity.

| trace | terminal t | adaptive error (rad) | carrier | geometric | geometric fraction |
|---|---:|---:|---:|---:|---:|
| radial base | 35000 | 11.215 | 8.629 | 2.586 | 23.06% |
| radial half seed | 35000 | 10.603 | 8.139 | 2.465 | 23.25% |
| radial half dt | 35000 | 10.911 | 8.312 | 2.599 | 23.82% |
| R487 3D | 15000 | 3.632 | 2.805 | .826 | 22.75% |
| R488 3D .394591845 | 14000 | 3.300 | 2.555 | .744 | 22.56% |
| R488 3D .38798 | 14000 | 4.757 | 3.881 | .876 | 18.42% |
| R488 3D .3894 | 14000 | 10.623 | 10.145 | .478 | 4.50% |

R483's terminal adaptive excess relative to local y0 instead is 2.102 rad, versus 2.588 for the y average. Minimum |q|=.417 on base, so no projection zero occurs, although projected amplitude dips to .411 and fails the conservative .5 readout gate. Subsampling by two changes geometric phase by at most .031 rad in the three perturbed radial runs, .0071 in R487, .082 at R488 .3894. Fractions are particularly uninformative when total drift is nearly zero. The 3D reference and R487 share the preparation and trace behavior and cannot be counted as independent physical replications.

## Corrected clock tests

Both designs use only simultaneous spatially local y,x,z channel measurements and a line calibrated before drift. This compensates a contemporaneous clock reading. It does not predict an unmeasured future internal state. Targets use the known simulation time during training. The radial base alone supplies all fitted feature coefficients, and only data before t=25000 enter those coefficients. The remaining radial 10000 units and the half-seed, half-step and cubic runs test transfer. All potentials here are orig, with a sponge in the radial evolution and a pinned periodic box in 3D.

The first design corrects the projected carrier with integrated norm, shape and y-intensity variation, as specified in protocol.md. It cuts the radial base maximum to 1.750 rad but misses 1 rad in all three perturbed radial tests and fails the projection amplitude gate. On the .407 3D y1 run at t=14000 its maximum error exceeds 6 rad.

After seeing initial failures the exploratory second design corrects the adaptive vector with ratios of internal powers. It retains the full vector amplitude without selecting an individual component. The features and regularization were fixed before retrieving extended R488 cloudml4 and cloudml5 traces. These data match the initial local snapshots through their shared intervals. The .394591845 cloudml4 trace already had a near-identical R487 counterpart, so that particular comparison is not blind.

| trace | raw adaptive max | corrected vector max |
|---|---:|---:|
| radial base t=25000–35000 | 11.215 | 2.281 |
| radial half seed | 10.603 | 2.020 |
| radial half dt | 10.911 | 2.022 |
| R487 .394591845 | 3.632 | .421 |
| R488 y1 .394591845 | 3.300 | .421 |
| R488 y1 .38798 | 4.757 | 1.685 |
| R488 y1 .3894 | 10.624 | 7.387 |
| R488 y1 .407 | 1.223 | 1.223 |

The .394591845 y1 3D case has minimum norm .920 and passes the one-radian criterion through t=14000. At .3894 even the y2 control reaches 15.88 rad and amplitude .362. The cloudml5 half-step snapshots only reach 7000 and do not test late convergence at these times. The shape correction transfers at one operating point. There is no demonstrated universal local clock calibration.

Replay with the repository Python at ../../round417/relational/.venv/bin/python, OPENBLAS_NUM_THREADS=1, running test.py, instrument.py, then forward.py. The frozen folder contains initial R488 snapshots projected with freeze.py. cloudml4.npz and cloudml5.npz contain the extended snapshots. extend.sh would replace them with more recent runs. The radial inputs are in ../../round483/after. transfer.csv, instrument.txt, forward.csv and forward.txt preserve numeric results.

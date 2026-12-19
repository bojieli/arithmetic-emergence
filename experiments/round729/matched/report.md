# R729 · Matched weak packet clocks in the balanced medium

**Measured centroid speeds nearly coincide.** In the faster pair the speeds differ by .000036. The moving-to-rest phase-rate ratios differ by .000165. A no-fit finite-packet prediction accounts for most of that difference. The plane formula alone misses the individual ratios by up to .002695.

## Test

The [protocol](protocol.md) retains [R727](../../round727/flying/report.md)'s full nonlinear 125-field solver, pulse-free preparation, fixed angular rotation .55, amplitude 10⁻⁵, length 160, static balanced tour, XY path and homogeneous controls. For the two measured internal Hessian masses m=.35943567 and .41562694, set κ/m to 0, .8 or 1.6 and mσ to 5.5. The preparation matches the *plane* group velocities under the series prediction c=.71276819. The spatial and temporal grids, launch rotation and detector windows use the same coordinate units. No boost is applied. No velocity is imposed during propagation or entered in the centroid extraction.

The fixed detector measures the positive rotating projection after temporal filtering, its circular intensity centroid and phase along that moving centroid. The readout compares endpoint differences over 49.152 time units. Normalize each rate to that species' stationary packet in the same medium, grid and time step. Compare with sqrt(1−v²/c²) at the **measured** speed, and with independent Fourier evolution of the supplied finite packets at dispersion ω(q)²=m²+c²q². The latter includes identical filtering and the stationary finite-width reference. The predictions use no fit to either output.

## Finest grid, h=.004 and dt=.001

| κ/m | Species | Measured v | Angular rate | Rate/rest | Plane ratio | Finite ratio |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 1 | −.00000002 | .36223761 | 1 | 1 | 1 |
| 0 | 2 | .00000025 | .41879581 | 1 | 1 | 1 |
| .8 | 1 | .34956847 | .31516620 | .87005376 | .87147619 | .87005557 |
| .8 | 2 | .34921739 | .36453038 | .87042508 | .87175320 | .87043033 |
| 1.6 | 1 | .53371775 | .23911520 | .66010593 | .66280088 | .66007632 |
| 1.6 | 2 | .53368203 | .27651888 | .66027135 | .66285749 | .66022670 |

For the slower pair the observed species difference in ratio is −.00037133, versus a predicted −.00037476. For the faster pair it is −.00016542 versus −.00015038. The velocities are not exactly matched. At the low winding the speed difference is .00035108 compared with a predicted .00034684, and at high winding .00003572 compared with .00002361. See the pair differences (`differential.txt`) and all measurements (`pairs.csv`).

## Refinement and checks

At dt=h/2, balanced maximum absolute differences from otherwise identical homogeneous runs at h=.016,.008,.004 are respectively .000362, .000097, .000026 in speed and .000289, .000078, .0000184 in phase rate. At h=.004 halving dt changes speed by at most .00000449 and rate by .00000530. Both time steps pass the .005 target for each observable. At h=.004, dt=h/4 the finite-packet ratio prediction misses by up to .00004464 for the tour but only .00000058 for the uniform medium.

In that finest balanced run the rates between first and second halves can differ by .000265, speeds by .000175. Projected intensity integrated across the profile stays above .99894 of its maximum. XY at h=.008, dt=h/2 differs from the matched uniform runs by up to .03013 in speed and .01623 in rate. Its projected power can fall to .363 of maximum and the finite-packet ratio discrepancy reaches .04443. Run checks (`results.txt`) cover all 72 trajectories.

## Limits and replay

The agreement supports common effective dispersion of two prepared moving projections under balanced coefficients. The clocks spread. Their finite-width stationary rates already differ from their masses. Imperfect matching, evolving envelopes and detector filtering prevent interpreting these residuals as a precision test of point clocks or a species-independent relativistic proper time for stable matter.

Run `sh replay.sh` in this directory to check and score the archived projections with NumPy. [GPU solver](fly.cu) and [lane dispatch](dispatch.sh) repeat the R727 workflow with an added dt/h argument and distinct working directory. [Source inputs](jobs.py) are the same six binary coefficient sets as R727. Each trajectory occupies 324,000 bytes.

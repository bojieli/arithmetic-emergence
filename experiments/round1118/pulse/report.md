# Do localized clocks follow an incoming scalar wave?

**Three widths of the same clock agree with the incident-wave prediction to within 1% of the peak response on long intervals. They retain measurably different offsets.** The main test varied the external wave independently of the clock. That separation mattered. Simply integrating the local field including the perturbed clock's own contribution produced larger errors.

![Extra indicated time and the difference from the incident prediction](pulse.png)

## Test

Use the same resting five-component rotating Gaussian as [R1109](../../round1109/isolation/report.md), now in spherical symmetry. The equations are the exact invariant sector of the smooth model. A small fluctuation in the common field scales the linearized carrier mass in proportion to the field. This motivates the prediction that the extra age equals the integral of the incident field perturbation. It does not guarantee that a nonlinear evolving object follows this law.

Prepare a radial neutral pulse centered on arrival time 3500, normalized to peak at 0.001 at the center in the absence of matter. Supply its field and velocity at launch and evolve freely. The analytic vacuum signal at radius ten is the average of the central Gaussian over t−10 through t+10, by the free radial wave equation. Compare each clock with its own zero-pulse twin by inverting the accumulated phase of the first internal harmonic at radius ten. Half the difference of the readings with positive and negative pulses isolates the odd response. Compare all 12,507,501 integer intervals starting and ending within 2000–8000 and lasting at least 1000. Peak response is the largest absolute interval-averaged excess rate. One ppm means one millionth of the elapsed simulation time.

## Broad pulse with standard deviation 600

The predicted final extra age is 1.503977. The largest predicted interval response is 895.35 ppm. These values use the finest tested grid with spacing .5 and step .05 for the numerical columns.

| Clock width | Extra age at 8000 | Worst rate error in ppm | Error relative to peak signal | Worst error using local mean in ppm |
|---|---:|---:|---:|---:|
| 60 | 1.511230 | 3.00 | 0.335% | 24.07 |
| 70 | 1.500494 | 4.94 | 0.552% | 63.95 |
| 80 | 1.493081 | 7.58 | 0.847% | 62.57 |

The original width-70 test gave 4.957 ppm. Halving the step gave 4.949, then halving the spacing gave 4.944. Each sign separately stayed within 4.97 ppm at the finest setting. The early reference had to be extended ten time units to bracket positive shifts. The original phase prefix was verified and all initial phases were subtracted to remove roundoff at zero. The sign-even contribution stayed below .16 ppm for all three widths. Reducing the wave amplitude tenfold at width 70 gave 0.525 ppm residual and 89.44 ppm peak response. The clock signal stayed above its launch amplitude throughout the scored samples.

The width-60 and width-80 final offsets differed by .01842 on the original grid and .01815 on the fine grid. This difference amounts to 1.21% of the predicted shift. The discrepancy at a particular late time is a different observable from the worst interval error.

## Short pulses and controls

At width 70, shrinking the pulse from 600 to 200 lowered the final response from 99.78% to 97.61% of predicted on the primary grid. Exploratory widths 100 and 50 gave 96.75% and 96.46%. The vacuum wave test at width 50 missed its one ppm field-error target with 1.574 ppm, then improved to .393 ppm after refinement. The fine width-50 clock response was 96.46% of predicted. The width-600 blank control had .0011 ppm field error on the original grid.

The observed rate changes support approximate sensitivity to an external scalar in this family. The apparatus requires a known pulse, a fixed detector and an unperturbed calibration for each preparation. The wave evolves in time. This test does not measure static gravitational redshift, determine a spacetime metric or show that arbitrary clocks agree.

## Reproduction

Run `sh replay.sh` in this directory. See the [initial test](protocol.md), [reference extension](extension.md), [controls](control.md), primary data (`results.log`), control data and independent interval enumeration (`control.log`) and [solver](pulse.cpp). The earlier [moving comparison](../../round1110/scalar/report.md) used a different estimator that included the clock's own field.

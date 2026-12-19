# Can an extended plane wave predict a moving packet's phase?

## What is being measured

The observer interpolates the complex first-harmonic signal Z at the moving center of a finite packet. For a uniform plane wave its argument is qx/h−ωt, where x is the measured center, q the phase increment per lattice site, h=0.2 the spatial spacing and ω the center frequency of the linear carrier. We remove this predicted phase before unwrapping the remainder sampled every eight ticks. Using the measured x isolates phase change from errors of the velocity estimate.

Define the resulting phase advance as

    Θ(t)=−arg Z(t)+qx(t)/h−ωt.

An initially Gaussian linear packet gives a further contribution from distinct wave numbers and their velocities,

    P(t)=atan(D⊥t/s²) + ½ atan(D∥t/s²).

Here s is the launch width. The two transverse curvatures coincide. This expression follows by integrating the Gaussian over wave numbers with a quadratic expansion of the frequency near the center. The [protocol](protocol.md) compares the slope of Θ−P with two estimates of the nonlinear frequency shift.

First, use gα² with g from [round 89](../../round89/normal/report.md) and α the launch amplitude. Second, take the [round 91](../../round91/strong/report.md) shift measured on an unmodulated plane at the same amplitude. Its phase increment is 2π/40, slightly different from 0.16. Multiply it by the ratio of the two weak coefficients to approximate this difference. This assumes a plane response can transfer to a packet and a linear estimate of spreading still applies.

## Main comparison

The 14 moving packets at amplitude 25 or higher in [round 88](../../round88/focus/report.md) include both widths. With a tolerance of 0.001 angular units per unit time the cubic estimate passed none, the plane estimate two. Both plane successes had launch amplitude 100. The median absolute discrepancy decreased from 0.00396 to 0.00204. The direction of improvement need not hold case by case.

For width 9.5, amplitude 60, the measured slope after the Gaussian correction was 0.00469. It was 0.00658 during the first half and 0.00336 during the second. The cubic estimate was 0.00855 and the plane estimate 0.01001. A concentrated signal can have a time-dependent phase response quite different from that expected for an extended wave.

## Controls and scope

The five weak moving references at amplitude 0.2 passed the 0.0005 test. The largest absolute residual was 0.0000198 angular units per unit time. In the shorter tests of round 87 neither nonlinear estimate passed at any of the five amplitudes of 25 or higher. The measured upper-plane shifts lowered the median absolute discrepancy there from 0.00919 to 0.00200.

Among the larger tests, width 9.5 and amplitude 60 gave 0.00469 over the first 361.6 time units and 0.00292 over the second half. A single uniform shift cannot describe both to the same precision as the weak Gaussian computation. In these strong cases the correction P itself is an assumption that fails to incorporate the observed nonlinear concentration. The resulting residual is a diagnostic of the whole approximation, not a measurement of a local material constant.

The rate estimates rely on the known central carrier to select the phase branch between observations. They measure departures from a specific time-dependent prediction. They cannot demonstrate that an observer without the carrier calibration would recover the same clock rate.

## Replay

Run sh replay.sh with Python 3 for the reductions. Run python3 extract.py to extract the measured center and complex signal again from the sibling rounds. The JSON records all amplitudes, first- and second-half slopes, maximum demodulated phase increment and both predictions. The mirror trajectory is a control for reflection.

On the seven primary strong enlarged trajectories and one reflection control neither nonlinear estimate met the 0.001 tolerance. The mirror control repeats a physical preparation with reversed direction. It does not provide an independent eighth test of the response law.

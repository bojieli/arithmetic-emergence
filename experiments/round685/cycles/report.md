# R685 · Can a local clock correct chirp without knowing its own frequency?

**Yes, with access to a local angular rate up to constant gain.** All 42 exchanges met the .01-cycle criterion with a rate reading every eighth of a cycle. No supplied width, distance, calibrated time interval or frequency enters this estimator. A phase-only observer with an uncalibrated but regular sampler also passed. **Pulse events and cycle counts by themselves leave an ambiguity**, even if the flights are perfectly reciprocal.

## Frozen experiment

The [protocol](protocol.md), [cases](cases.py), [observer](estimate.py), [new solver](pulse.cpp) and [scoring code](run.py) were fixed before simulations. SHA-256 of [freeze.sha256](freeze.sha256) was 905a76162365670842c157ae334e38d36958213794b03cc4491fa629aa869a6a. These are prospective numerical holdouts with known design parameters. They include repeated parameter variants and are not independent random draws.

The solver repeats the exact seven-hop nonlinear axial sector in [R679](../../round679/pulses/report.md), adding native momentum projection and variable initial phase. Two spatially localized wave clocks, or one coherent control, make three round trips. A and B drive the neutral channel at five adjacent sites over 2.6 of their own cycles. Transmission is assigned to the waveform center, 1.3 cycles after trigger. Each detected turn triggers the next pulse. All fourteen independent scans recovered the same three positive peaks at B and three negative peaks at A as the transducer state machine. Both unwrapped phases increased throughout. Separation ranges from 43 to 74, widths from 7 to 15 plus a uniform control, with same and distinct transverse modes. See detector logs (`results.txt`).

An exchange consists of A transmit, B receive, B transmit and A receive. The target is the mean of B's receive and transmit phases minus the mean of A's phases simultaneous with those events. Simultaneous samples are reserved for scoring. We subtract the inferred A midpoint from the B mean. This defines an offset for that exchange, even when the clock frequencies differ.

## How the observer works

For the complex local projection Z of the clock and the same projection P of its native velocity, read

    R = g Im(conj(Z) P) / |Z|² .

The sensor gain g is positive, unknown and fixed over an exchange. R equals a constant times instantaneous phase speed. The observer stores R at the transmit phase, each subsequent eighth-turn crossing and reception. In the simulation these observations are interpolated between successive local phase samples. Accumulate trapezoids of 1/R against phase. Invert the accumulated sum at half its final value to obtain the corrected A midpoint phase. Any common positive gain cancels. Multiplying it by 10,000 changed inferred midpoints by at most 7.2×10⁻¹⁵ cycles in the audit (`sampling.csv`).

This uses the kinematic relation between field and momentum. It requires access to the velocity variable, or an equivalent sensor, rather than a force law or packet model. The simulator uses calibrated units for preparing the initial fields and propagating them. Nothing in the result derives those units or global evolution from cycle counts.

## Measured limits

A trial passes only if all three errors are at most .01 cycles. Individual scores (`score.csv`) include the flight and turnaround contributions.

| Observer | Exchanges passed / 42 | Trials passed / 14 | Worst absolute error, cycles |
|---|---:|---:|---:|
| Event midpoint alone | 18 | 1 | .053995 |
| Rate once a cycle | 25 | 3 | .066630 |
| Rate every quarter cycle | 42 | 14 | .005832 |
| **Rate every eighth cycle** | **42** | **14** | **.004393** |
| Rate every 1/32 cycle | 42 | 14 | .005686 |
| Uniform unknown local cadence, phase alone | 42 | 14 | .005791 |
| Eighth-cycle rate with ±.005 gain drift | 7 | 0 | .016168 |
| Local cadence with ±.005 drift | 11 | 1 | .017639 |

The gain drift ramps linearly against elapsed phase. Counting speed drift ramps linearly against elapsed coordinate time. The equal-cadence method uses the sample index halfway from transmit to receipt. It assumes a stable local time base, even though its period is unknown. The raw method passed all three rounds only in the coherent control. The refined spatial and temporal versions of case 2 gave maximum eighth-cycle errors .00344 and .00409 versus .00355 originally.

Correcting chirp still leaves unequal flights and turnaround curvature. Even an exact coordinate midpoint differs from the target because A's phase at the midpoint of the two B events differs from the mean of its phases at those events. The largest flight and curvature terms were .00331 and .00466 cycles. Finite integration error can partially cancel either term. The smaller measured worst error at eight samples per cycle does not establish an optimal cadence.

### Detector sampling audit after scoring

The original three-point peak fit uses adjacent solver samples. Reassigning either receipt to its peak sample or its confirmation sample gives a worst error of .01012, with 40 of 42 exchanges passing all four assignments. The [irregular sample test](irregular.md) instead fits peaks against local phase at nonuniformly spaced observations. Independent random skips of 1–5 and 1–20 steps at each end gave 420/420 passes per setting across ten resamplings, maxima .00450 and .00557. These resamplings (`irregular.csv`) retain the original physical trigger electronics and pulse trajectories. They test stored-readout sensitivity, not sparse hardware regeneration.

## Why events alone cannot settle the offset

For a signal delay D in both directions, let A and B clock histories be A(t), B(t). Replace them by A(g_A(t)), B(g_B(t)) with

    g_A(t) = t + ε sin(πt/D)
    g_B(t) = t − ε sin(πt/D),    |ε| < D/π .

Both maps are increasing. Since g_B(t+D)=g_A(t)+D and g_A(t+D)=g_B(t)+D, every phase-triggered transmission has an indistinguishable reception in the transformed history. This holds for arbitrarily many staggered transmissions and delays determined by local cycle increments. The simultaneous phases can change. This is a statement about inference from the event channel alone, allowing arbitrary monotone clocks.

A finite numerical example (`ambiguity.csv`) uses the measured trajectories directly. Reparameterize A only, keeping its full transmit drive and the last ten coordinate units before receipt unchanged. Between those regions use a piecewise linear time change advancing A by .5 coordinate units at each B event and restoring zero shift at the boundaries. Slopes are .985–1.022 rounded. The local event phases and flight times stay fixed, but target offsets shift by .03193–.03370 cycles. No estimate using only those observed events can guarantee .01 accuracy in both histories. This construction does not claim that the reparameterized fields solve the same equations. A physical waveform model or an additional rate observation can reject that alternative.

## Scope and reproduction

The result gives a local chirp correction under fixed detector gain, well-resolved phase, known event association, a powered transducer, later exchange of readings and the usual reciprocal-flight midpoint convention. It leaves autonomous clock formation, preferred simultaneity and the origin of evolution order open.

Run `sh replay.sh` then `sh audit.sh` here using clang++ and NumPy. PYTHON can override the default project interpreter. Both scripts are local CPU only. The generated traces contain step, neutral field and complex clock at A and B, event code and the two raw projected angular rates.

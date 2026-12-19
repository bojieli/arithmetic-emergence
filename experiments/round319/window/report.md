# The canceled wave returns at the predicted time scale

**The three outputs suppressed at period 1,642,863 grew to 31.19%, 27.11% and 41.28% of their constructive references by twice that time.** A signed complex prediction from the original inputs tracked the reappearance. Each percentage uses the constructive reference at the original target, held fixed throughout.

![Cancellation intervals and subsequent return of the second harmonic](window.png)

## What was new

The [R315 design](../../round315/cancel/methods.md) selected one input phase so that two pairs nearly cancel in a specific Fourier component. Their effects depend on time. Here we preserved all 12 n32 launch settings, including three destructive settings and their controls. The original endpoint was already known. The [prospective extension](protocol.md) predicted the widths from more densely sampled trajectories and the signed complex outputs at later times.

We ran 3,285,726 periods per launch, recording 1,150 times including launch. Every one of the 648 overlapping raw records agreed exactly with the original runs. The signed complex error across the 12 histories never exceeded 0.000395 of the appropriate constructive reference, below the declared 0.001 limit. On the three destructive settings the errors at the final readout were 0.0000119, 0.0000516 and 0.000288.

## Width of the suppression interval

Define the interval around the selected endpoint by an output amplitude below 0.1% of the reference. Linear interpolation on the 200-period grid gave widths of 23,557.4, 5,513.1 and 2,282.3 periods. The fixed forecasts were 23,557.4, 5,513.2 and 2,282.4. All six predicted crossings were inside the actual 200-period sample brackets.

The apparent subperiod agreement in these interpolated widths needs qualification. The two crossings for a given launch shifted together by approximately +5, −11 or −18 periods, respectively. Their difference is much less sensitive to that shift than either crossing time alone.

## Direct check at individual periods

A [supplementary run](finer.md) sampled every period within the six brackets selected from the original data. Each bracket contained a single threshold crossing. The resulting integer widths were 23,558, 5,513 and 2,282 periods. Every relative width discrepancy was below 0.016%, compared with the prospective 2% tolerance. All 156 overlapping records agreed exactly. Sampling was dense within the brackets. It does not exclude unsampled recrossings elsewhere.

The result is specific to one temporal branch of one generated harmonic in the selected finite ring. It measures cancellation and reappearance of that component. It establishes no disappearance or creation of total energy. No zero-coupling trajectory was acquired over the doubled horizon.

Measurements (`results.json`) · Discrete crossing check (`fine.json`) · [Replay](replay.md) · Vector figure (`window.svg`)

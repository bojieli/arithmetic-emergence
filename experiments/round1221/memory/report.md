# Time and position offsets after the field returns to its original value

A passing pulse leaves the two weak oscillations about **9.014 time units ahead** of a stationary reference. A pulse of the opposite sign leaves them about **6.053 units behind**. In both experiments the imposed initial background wave has passed by the time of measurement. The field also moves the packet to a different position. This is a comparison of initially synchronized simulations in fixed laboratory coordinates.

## A prediction for two pulse shapes

Use the [one-directional transformation](../../round1219/wave/report.md) with a pulse ρ=1+bF(s), s=ct−x−96, supported on 0≤s≤64 for the departure from unity. All forcing is in the initial data. The [protocol](protocol.md) chooses a quintic rise over 32 followed by its reflection, and a second shape F=sin²(πs/64). Let b=r−1 for the quintic. The mean of F is 1/2 in both cases and the mean square is 181/462 or 3/8 respectively. Choose the sine amplitude so b+b² mean(F²) matches the quintic value.

After passage U=u+Δ with Δ=∫(ρ²−1)du. The predicted center has x=cΔ/2 and time T=t+Δ/2. Both shapes therefore predict the same timing offset 32[b+b² mean(F²)]/c. The exact statement concerns the continuum linearization and the transformed initial data. It applies to the local waveform at the transformed center. A dispersing energy centroid can trace a different path while the pulse overlaps the edges of the packet.

## Measured offsets at laboratory time 240

Two harmonics of the same mixed field use their unforced calibration and the predicted common path. At h=1/8 the nonlinear runs (`scores.csv`) give the following offsets from 240.

| Quintic extremum | Amplitude scale | Pulse | Prediction | First | Second |
|---|---:|---|---:|---:|---:|
| .8 | 1/16 | Quintic | −6.05176 | −6.05276 | −6.05317 |
| .8 | 1/16 | Sine squared | −6.05176 | −6.05276 | −6.05312 |
| 1.25 | 1/16 | Quintic | 9.01173 | 9.01403 | 9.01409 |
| 1.25 | 1/16 | Sine squared | 9.01173 | 9.01397 | 9.01403 |
| .8 | 1 | Quintic | −6.05176 | −6.40146 | −6.40936 |
| .8 | 1 | Sine squared | −6.05176 | −6.40374 | −6.41103 |
| 1.25 | 1 | Quintic | 9.01173 | 9.67324 | 9.67692 |
| 1.25 | 1 | Sine squared | 9.01173 | 9.67120 | 9.67484 |

The largest weak-clock discrepancy from the predicted endpoint is below .0024. At weak amplitude the measured nonconstant energy centers lie within .064 of the predicted positions −5.89853 and 8.78355. Their small fitted velocities over times 200–256 reach .00642c. We have not established that they stay at rest indefinitely.

All weak-clock intervals of predicted duration at least 32 in the record through 256 pass the 500 ppm criterion. At full amplitude, over 200–256 the two rates agree with each other to within 63 ppm on the finer grid while each can miss the predicted rate by over 3,200 ppm. A shared offset is insufficient to validate a universal clock. This experiment uses a traveling background whose two-dimensional conformal metric is flat. It also assumes a known detector trajectory and an external rest record.

Run sh replay.sh here with the saved trajectories or move data aside for fresh integration. [Implementation](memory.cpp) · [Scoring](score.py). The h=1/4 control and h=1/8 run make the same pass decisions. The 10⁻¹⁰ interval tolerance admits exact boundary cases.

# Can two rhythms keep time while a wave stays concentrated?

With an inward phase, both pulse directions kept over 81% of the current nonuniform energy within 24 units of the predicted center through time 256. The distinction between current and initial energy matters. Only one direction kept at least 80% of its initial energy there.

Minimum fractions across the full run at spacing 0.125 and time step 0.03125 are shown below. Each pair is ordered by pulse parameter 0.8 then 1.25.

| Initial phase | Share of current energy | Local energy relative to launch |
|---|---|---|
| Inward | 82.27%, 81.51% | 78.26%, 81.50% |
| Flat | 67.04%, 65.62% | 62.57%, 65.61% |
| Outward | 46.24%, 44.69% | 46.22%, 44.80% |

All three preparations passed the timing criteria for both pulses. Reversing the phase isolates a change in concentration even when timing still works. Halving the time step at fixed spacing 0.25 left both inward fractions unchanged to six decimal places. The independent finer grid gave the same threshold decisions.

The initial widths and phase were chosen to focus near time 128. This demonstrates finite-duration concentration in one spatial dimension. It leaves long-term stability and higher dimensions open.

See [protocol](protocol.md), results (`scores.csv`) and [replay](replay.sh). A clean replay reproduced the score checksum (`checks.sha256`).

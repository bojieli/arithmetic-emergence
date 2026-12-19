# Can field readings give time to events with no timestamps?

With uneven event spacing, seven reference readings reduced the timing error at withheld events from 4.35% to 1.02% of the interval. Two probes that shared the same drift agreed exactly in the absence of noise while assigning the wrong time. Nearly regular event spacing supplied a timing cue of its own.

## What the observer receives

Consider a flat 1+1 dimensional causal diamond with null coordinates $u=t-x$ and $v=t+x$ between zero and one. Event P precedes Q if both coordinates increase or stay fixed, with at least one increasing. The target is the normalized frame time $t=(u+v)/2$. An absolute time unit and proper durations on arbitrary moving trajectories are outside this test.

At every event, two labeled counterpropagating complex fields have phases

$$
θ_1=6πF(u)+φ_1,\quad θ_2=6πF(v)+φ_2,
\qquad F(z)=z+0.58\sin(2πz)/(2π).
$$

Each field solves the ordinary wave equation exactly, since a function of either null coordinate has zero mixed derivative. The offsets are random. The observer gets principal phases with independent Gaussian errors, randomly permuted event identifiers, and the immediate causal predecessors of each event. It receives no coordinates, timestamps, sampling law or chirp function.

## Exact ambiguity

Replace u and v by $U=F(u)$ and $V=F(v)$. The derivative of F is positive everywhere. Every causal comparison survives. In these alternative coordinates the recorded phases describe constant-frequency waves, also valid solutions, with assigned time $(U+V)/2$. For example the event at u = v = 0.25 now has time 0.34231. Either history can produce the same observed data if the sampling law is unspecified.

A second probe gives wrapped phases $1.4π(z-0.5)$ for z equal to u and v. The observer knows this reference uses a single arc within the principal phase range. Its endpoint readings set zero and span. This supplies a physical assumption of constant frequency in the target frame. For the shared-drift control, replace z by F(z) in the reference too. The same change of coordinates then hides the drift of both probes exactly.

## Prediction without timestamps

Start at the unique first event. For each primary channel add the principal phase increment along each incoming edge to the predecessor's unwrapped value and average the candidates. Normalize by the unwrapped phase at the last event. This step assumes sufficiently small edge increments and can lose cycles. The mean of the two normalized channels is the uncorrected estimate.

Supply reference readings at seven events including both endpoints. The experimenter chooses six roughly spaced intervals on each null axis and randomly pairs the five interior anchor levels across axes. The decoder sees only the anchor identities and readings. For each channel it fits a piecewise linear map from normalized primary phase to normalized reference phase. Interpolate the two coordinates independently and average for corrected time. Predict withheld reference phases using the same endpoint readings. The decoder never sees target times.

For a grid with n subdivisions per axis, jitter each interior level independently by up to 0.31 grid steps. For the uneven grid further transform both axes by $z-0.5\sin(2πz)/(2π)$. Both grids have the same abstract partial order. Exclude every event sharing either null coordinate with a calibration event. For n = 24 this leaves 324 scored events per trial. Report mean within-trial root mean square errors over 40 independent simulations. Events within each simulation share coordinates and calibrations.

## Results and controls

At noise standard deviation 0.02 rad in all readings, the following errors are fractions of the full time interval. The order-only baseline divides the longest chain length in edges from the first event by the longest chain across the entire diamond.

| Sampling and reference | Order only | Primary phases | Corrected phases | Withheld reference error before and after |
|---|---:|---:|---:|---:|
| Nearly regular, independent | 0.00528 | 0.04614 | 0.00703 | 0.28789 to 0.04622 rad |
| Uneven, independent | 0.04022 | 0.04351 | 0.01020 | 0.27138 to 0.06546 rad |
| Uneven, shared drift | 0.04025 | 0.04351 | 0.04357 | 0.02555 to 0.02627 rad |

Nearly uniform null sampling makes normalized chain length an effective clock. Uneven sampling exposes its dependence on that design. In clean shared-drift trials on the uneven grid, withheld probe errors were zero to numerical precision while the corrected timing error was 0.04333. In clean independent trials the timing error was still 0.00964 because seven anchors constrain a nonlinear calibration only approximately.

At 0.08 rad noise and n = 12 with nearly regular sampling, the inferred endpoint phase span missed the true value by more than π in at least one channel in 14 of 40 independent-reference trials. At n = 24 and 48 this count was zero. Endpoint agreement alone cannot exclude local cycle errors.

A stable external reference can constrain reparametrization at its measured events. Smooth interpolation then gives a testable prediction between them. The experiment assumes the wave law, two distinguishable channels, an ordered null grid and the reference source. It leaves open why an independent source should provide a stable physical rate.

Run python3 run.py to regenerate results.json. A clean rerun matched byte for byte.

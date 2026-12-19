# A displaced receiver without launch-center labels

The R209 fine free boost passed local timing and phase-derivative tests on a fixed axis. On the coarser mesh the local estimator had an approximately 6% bias. At d4 L60 the free .35 case met all local relative delay checks, while .20 missed one check and most local derivative checks. Those prior results are known. The graph has a five-state counter. Does the charged signal survive unknown receiver placement and the magnetic gauge convention, given the same detector calibration?

## Field and placement

Use the identical R209 d4 L60 γ=.032 model with h=.05 on 1200³ sites. Launch rest, boosts and translations at .20 and .35, then .275 and −.20 if feasible. Use the same common focused laboratory phase, exact stroboscopic branch and positive charge convention as the main study. Repeat the direct solver with new readouts and compare global D lines to available R209 records, requiring normalized signal errors below 10⁻⁷. For new velocity holdouts, independently check free spectral forecasts and validate the original center's stationary and control consistency. Keep all observations on the same packets. A reflection in W should map the signs of the velocities, so the reversed case is a symmetry control.

Use sensor centers in lattice units (a,b,c) measured relative to the fixed launch origin. Treat (0,0,0), (1,0,0), (0,1,0), (0,2,0), (−1,−1,0), and (0,0,15) as primary diagnostics. Additional spatial holdouts are (10,0,−15), (7,−6,15), and (−16,12,0). All offsets are fixed before acquisition and all sensors are passive. The labels are used only at acquisition, for scoring or by explicitly privileged controls. Index each stream locally by i,j in [−2,2] on the tile and by the relative axial coordinate in ±4.5. The velocity estimator searches within ±3 and may follow its inferred line within ±4. No global moments enter the local estimator.

## Receiver channels

Write θ=4π/5. In the launch gauge the positive-frequency character is ψ and the coefficient measured in a fixed residue basis at x,y is ψ exp(−iθxy). A positive Y step adds x to the counter. From the relative tile center, following X by i and Y by j transports the root residue by (a+i)j. The transported local value at that site is therefore

    Rᵢⱼ = ψ(a+i,b+j,w+c) exp(−iθ(a+i)b).

A unit W step has no shift in this gauge. All relative W observations are transported from the receiver's central reference along the ordered W route. Under arbitrary changes of residue origin at individual vertices, edge shifts and charged readings transform inversely, leaving only a single unknown root phase. Test the cancellation by explicit modular routing and site-dependent rephasings on synthetic raw five-residue readings. Reversing the X,Y order multiplies R by exp(−iθij). The difference is the signed rectangle product.

Let χ(0)=1 and χ(nonzero mod 5)=(√5−1)/4. Normalize coherent tile sums by 5Σχ². Compare a single central site, a naive χ(j) projection using fixed z without transport, the two transported χ(j) tile orders, and a five-template receiver

    Vₛ = Σᵢⱼ χ(j+s) exp(iθsi) Rᵢⱼ / (5Σχ²),  s=0,…,4.

Here V₀ is the X then Y detector. When ψ≈χ(y) times a slowly varying envelope, the root-of-unity sum in i strongly suppresses all templates except s=b mod 5. The blind choice uses only the maximal Σ|Vₛ|² over |W|≤3 at t=29.4, ties by smaller index. A comparison uses the actual b residue. No channel may adjust the velocity, gain, phase or start time by launch label. Report all timing results, the relative pilot amplitude compared with the best template and a separate usability cut at 10% RMS of that best template. This cut compares amplitudes within the same detector tile. It does not represent an absolute physical noise floor.

## Calibration and tests

The primary calibration is the same stationary center library for every sensor, using the centered X then Y detector and the broad H,W registration rule in register.md. This provides neither the actual offset nor the moving axial center. Use the original derivative estimator and linearly interpolated U, D=βP. For a privileged comparison, use a stationary launch colocated at the same displacement through the same receiver channel, estimating its axial position from the stationary pilot and setting its velocity to zero. A matched stationary library may encode the transverse offset and is a distinct calibration. Include a blank raw control. Record whether stationary probes are spuriously classified as moving. A speed below 10⁻⁷ in magnitude is stationary.

Each timing comparison requires a unique branch decision by the broad rule, a measured endpoint delay ratio within ±5%, maximum accumulated age residual below 1% of predicted terminal age, consistent phase lift and no receiver exit. Separately report the full 99 relative-delay checks. Use independent GPU unprojected sphere sums at every sampled center, testing each receiver's actual transverse displacement and inferred axial position. Require more than .5 of both intensity and signed charge throughout for moving and stationary fields. No center may be changed for enclosure. Report the outcomes under both stationary match assumptions. Raw amplitude, false positive translations and missing candidates remain visible. These are parameter sweeps on shared signals. There are no independent trials across different detectors or calibrations.

Expect that at least one one-site Y displacement severely suppresses the X-then-Y channel. Predict the blinded bank identifies the correct b residue on all primary placements and restores the centered boost's endpoint status at least on the one-site controls. Expect that one sufficiently distant offset changes timing under a centered calibration and that matching the stationary profile helps in at least one such case. No prediction of universal recovery follows from the ideal slow-envelope formula. A matched incoming radial spectrum, local edge directions and transport, a stationary library, a metric and complex access to the counter harmonic are external resources. There is no simultaneous arithmetic intervention.

## Run order and duration

Existing GPU3 queue has priority. Preserve all current trajectories. Start these tests only after the previous local acquisition finishes. Stop by 05:25 UTC, retaining partial coverage if needed. First run all nominal-speed controls and then the held-out and signed launches. Include a separate short smoke test before the large acquisition when possible. No other GPU is used.

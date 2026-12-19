# Two arithmetic transmissions in one seven-counter field

## Why change the carriers?

R166 showed that the response to the first collision could remain in the detector throughout the second. Opposite-moving pulses from different slots could also collide at displaced locations. In the ideal equal-speed geometry, the signal from their crossing can reach the origin at the same time as the later intended collision. A different temporal spacing alone does not guarantee separation.

Here an axial carrier k means the site factor exp(iδkw) with δ=2π/7. It is distinct from the counter harmonic, which refers to translation of z. Write the first counter amplitude as

\[
 F(w)=\sum_{j=1}^4 F_j(w)e^{iδk_jw}.
\]

The interaction sources the mean through squared magnitudes of bond differences. Each cross term in this expression has an axial carrier at a **difference** of the two source indices. For real measured fields the signs ±d are conjugates. Assign the first pair indices (0,1) and the second (2,6). The six pairwise unsigned differences in order (01,02,06,12,16,26) are 1,2,1,1,2,3. Only the desired second pair has difference 3 up to sign. We measure its oriented difference 6−2=4.

For four distinct inputs this is a minimal alphabet for a unique **complex** difference. The exhaustive check in audit.py finds no such assignment for 4 or 5. At 6 the 48 ordered assignments with a unique last difference have difference 3, which equals its negative and has no imaginary quadrature. At 7 there are 84 valid ordered assignments, exactly two if the first two indices are fixed at 0,1. This finite result concerns a quadratic measurement with four distinct discrete carriers.

The detector at d=4 applies eight centered seven-site averages to the demodulated field. At site frequency p its response is

\[
 H(p)=\left[\frac{\sin(7p/2)}{7\sin(p/2)}\right]^8.
\]

It annihilates other exact carrier lines. The actual packets have finite spectral width and evolve nonlinearly. Products of higher order can regenerate the selected difference. The counting argument therefore motivates a filter, without proving perfect isolation or predicting the signal magnitude.

## Dynamics and observations

This is a modified seven-counter law. Relative to R164 use x,y,z modulo 7, w on an axial ring of physical length 120, ε=1/4 and step h=ε/7. The x step increments x, the y step increments y and adds x to z, and the w step increments w. The free Laplacian weights unit moves by k=Kε² and long moves of seven by 1+K−k. Long transverse moves are identities on this tile. For the interaction, distribute k over the axial unit and six-step bonds with weights 6/7 and 1/7. Their combined symbol has zero derivative at each seventh root. Use the same six-power potential of the filtered mean, saturating bond coupling γ=.032 and four-step schedule as R164, with force prefactor 1/49.

The field consists of a mean plus counter harmonics 1 and 2 and their conjugates. Other harmonics initially vanish. This subspace is closed because the bond force acts on each nonzero harmonic with the same mean-dependent real weights. scalar.py compares the seven real accelerations with the modal reconstruction at random states on a shorter ring. The maximum absolute difference is 2.67×10⁻¹⁵ and the third harmonic leakage below 6×10⁻¹⁶. This checks one implementation of the force. It does not constrain discretization error in the full trajectories.

The clock is harmonic 2 with transverse vector exp(−2iδxy)f_y. The lowest vector within this sector is obtained by power iteration on 8−L, where

\[
 (Lf)_y=(4-2\cos(2δy)) f_y-f_{y-1}-f_{y+1}.
\]

The nominal launch used a 500-iteration approximation. Its maximum eigenvector residual is 1.09×10⁻¹⁰. The 2,400-iteration eigenvalue is 1.27512946948877. We repeat b=2 with the converged launch constants as a sensitivity check.

The centered clock of amplitude .15 and support radius 19.5 is smoothed by 12 successive seven-site averages before propagation. Its initial center is shifted by the nominal travel to focus as in R164. All four sender packets have amplitude 3 and compact radius 2.5. They start at ±30 and ±(30+246/28), without resets or additional forcing. The data columns are a=2 then −2 modulo 7, and the same row b is sent in both slots. Thus the two desired labels are 2b and −2b modulo seven. Inputs are preloaded. This tests reuse of one receiver for related messages. It does not test dynamically choosing the later message. The deterministic clean launch has no injected background noise.

All detectors use a single fixed window at the origin extending ±24/28. We take a simultaneous measurement, so axial delivery would require at least .780 additional time units at nominal speed, even before accounting for transverse operations. Let A and B be the measured first-counter coefficients at the two carrier indices of the slot. Let Z be either the normalized spatial harmonic of the projected clock intensity or the spatial harmonic of the mean, evaluated at the oriented difference. Each receiver reports

\[
 4\,\operatorname{round}(2\arg(Z A\bar B)/δ)\pmod7.
\]

Four inverts doubling modulo seven. A and B are local phase references. No raw source phases or numerical operands are supplied to the decoder. We require both references above 10⁻⁶, projected power above 10⁻⁶, normalized clock contrast above 1.024×10⁻⁹ or mean amplitude above 10⁻⁸. The two Z channels are evaluated independently. A diagnostic also combines the two Z phases without local A or B, multiplying the rounded doubled difference by the modular inverse of four, 2. Different carrier choices can introduce different propagation phases, so that diagnostic lacks an exact cancellation guarantee.

## Initial fixed times

The primary observation indices are 206 and 262 in units of 1/7, or T≈29.43 and 37.43. In row order b=0,…,6 the expected early answers are 0,2,4,6,1,3,5 and the expected later answers are 0,5,3,1,6,4,2.

* Both channels recover all seven early labels. The first-only runs produce all seven as well.
* The later mean gives three correct labels, at b=0,1,6, and four abstentions. The later clock gives seven abstentions, even with both local phase references present. The separate later-only runs have these same classification counts. At this time inadequate signal is a problem even in isolation.
* Ignoring its magnitude gate, the later clock phase would give all seven correct labels. Its weakest observed contrast is about 1.35×10⁻¹¹. Treating these phases as valid would revise the decision rule after seeing the data.

At both observations, a ±4 interval around the fixed origin contains approximately .534 then .383 of the signed charge, and .533 then .388 of projected intensity. Thus the original clock localization criterion already fails at the later observation. None of the following readout changes improves the actual concentration.

## A time held out across rows

We selected 217/7 and 277/7 after examining **b=2 alone**, then froze them before evaluating other rows. This tests whether a useful observation time transfers across b. The latter time is about 39.57.

The mean recovers both labels in the training case and **all six held-out cases**. The clock succeeds on both labels in four of the six held-out cases. For b=0 its later answer is blank even in isolation. For b=3 it reports 4 instead of 1 in the train, while the separate late-only run succeeds. Turning off the magnitude gate would not fix this error. At these later times projected intensity within four is .4995 then .3607, and the corresponding signed charge fractions are .501 then .353.

## How much of the old signal reaches the new channel?

Compare the seven-counter law to itself, changing only the second pair's carrier addresses. For b=2 call Z₀ the empty record, Z₁ the first-only record, Z₂ the later-only record, and Z₁₂ the combined record. In this diagnostic the complex clock coefficient is unnormalized before subtraction. Define

\[
 L=Z_2-Z_0,\qquad P=Z_1-Z_0,\qquad M=Z_{12}-Z_1-Z_2+Z_0 .
\]

L is the direct later signal, P residual earlier signal and M their joint effect. None of these subtractions enters the detector. At 277/7, for the mean, reusing (0,1) gives |P/L|=2.151 and |M/L|=3.960. The distinct (2,6) gives |P/L|=1.73×10⁻⁶ and |M/L|=.0943. Both later-only runs return 3. With both pairs the reused carriers give 6 and the distinct carriers give 3. This comparison isolates the effect of the carrier choice within the same dynamics.

The corresponding clock ratios change from .234 and 7.05 to 3.83×10⁻⁶ and .203. The reused-carrier clock gives a wrong answer even in isolation. Thus the clock comparison alone cannot attribute its error entirely to mixing. At the original 262/7 time the new clock carriers reduce the earlier residue to .000063 of the direct magnitude, yet the direct signal itself is much smaller than the gate. Separation and detectability are different requirements.

## Controls and limitations

Across 33 trajectories there are 31 slots lacking at least one intended input or measured with γ=0. Each local detector abstains on all 31, at both the primary and later schedules. The controls include isolated early and late launches, missing senders, wrong pairings, the empty clock and disabled coupling. This count concerns the fixed slots. Gate values determine what is visible. At the later fixed schedule the difference of the two mean phases without A,B also recovers all seven products, while the difference of the two clock phases recovers five.

A retrospective timing check evaluates 33 frames per slot for all seven rows. At times 192/7 through 224/7, the early mean has 217 correct calls and 14 abstentions. At times 248/7 through 280/7, the later mean has 136 correct, 88 abstentions and seven wrong. The corresponding clock counts are 133 correct, 93 abstentions and five wrong early, then 25 correct, 201 abstentions and five wrong late. These overlapping samples are highly dependent. The favorable fixed later time is not a reliable general trigger rule.

Signed charge drifts by less than 2.6×10⁻¹⁵ relative to its first recorded value. Repeating the b=2 train with the refined clock profile and gap preserves the fixed decisions at both schedules. Across the two target frequencies and all recorded times, the largest changes in the normalized intensity and mean harmonics are below 8×10⁻¹⁵ and 2.5×10⁻¹⁶ respectively. In this launch the small eigenvector approximation is insufficient to explain the weak signal.

## Sensitivity to the detection threshold

A second follow-up holds the original times fixed. We changed only the late clock gate to 10⁻¹¹ after inspecting the seven a=2 trains. This reproduces all seven pairs in that panel, without extra false calls on its controls. Changing the carriers back to 0,1 leaves a wrong later decision even when the first pair is absent. The threshold correction is specific to the new carrier.

For a separate test we froze that gate and generated new a=1 runs with new source phases, b=1,3,4. All three return both correct labels under the revised clock gate. All three late readings abstain at the original gate. The weakest new active contrast is 1.47×10⁻¹¹. Omitting either late sender at b=3 silences the missing slot and preserves the first answer. The disabled run is silent in both slots. The independently scheduled delayed mean also gives the expected outcomes in these six trajectories. The three successful fresh products do not establish all 49 pairs, robustness to noise, arbitrary independent phases, or operation without a programmed detector.

The principal result is narrower. Carrier choice can reduce the contribution of prior and crossed pulses in a fixed field enough to decode two related transmissions without a reset. The detector still needs adequate amplitude, a timing choice and reference access. The localized intensity continues to disperse.

## Files and replay

Run `sh replay.sh scores` for scoring from the compressed traces or `sh replay.sh` for a fresh single-thread C++17 run. Python 3.9+ and a compiler named c++ suffice. The shipped seven.cpp and scalar.py are self-contained. The optional provenance scripts build.py and makeaudit.py refer to R164. File checksums of archived scores are machine specific.

The archive includes 33 initial/control trajectories, one refined eigenvector check and six fresh tests. See protocol.md, delayed.md, precision.md and sensitive.md for their ordering. score.log gives primary labels and gate ratios. In summary.log indices 0 and 1 denote respectively clock and mean. Label 7 means abstention. The three outputs are early, late and two-slot phase difference. Invalid slots are tested individually. contrast.log records the empty-subtracted same-law comparisons and scoretest.log records the additional sensitivity panel. Each archived trajectory after its parameters records time, peak amplitude bound, signed charge and its center, charge and projected intensity fractions within ±4, local weighted intensity, then seven triples of complex coefficients in order of frequency. Each triple is normalized clock intensity, mean and first counter amplitude.

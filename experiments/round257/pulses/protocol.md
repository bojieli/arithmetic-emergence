# Does a localized packet exhibit the exact short-wave obstruction?

The preceding [resonance result](../../round247/resonance/theorem.md) concerns exact plane waves approaching a phase match. A smooth finite envelope has a range of momenta. Their responses can cancel after the two envelopes separate. Predict that signal directly from the initial conditions of a finite packet. Measure both the free quadratic Q and the [corrected energy](../../round231/shadow/derivation.md) E. Use the full neutral two-dimensional recurrence and periodic transverse and axial boundaries, without imposing the diagonal restriction during evolution.

## Launch

Read schedule.json for the 27 fixed conditions. Two localized packets have central indices $(k,k)$ and $(-2k,-2k)$, with k nearest the analytic resonance in the indicated box, shifted in detuned controls. The square Fourier support of each packet has integer offsets from −J to J in both coordinates. Use separable amplitude weights proportional to $\\exp[-s^2|2\\pi j/N|^2/2]$, normalized to unit sum. Give each mode its exact free previous-slice value on the positive branch. Multiply by the phase shift for the prescribed displacement of the envelope center, and a common carrier phase for each packet. Add the complex conjugates for a real field. This is a finite Fourier packet. The truncation at at least five spectral widths and the real-space periodic images are part of the specification.

Choose the initial centers to coincide after 64 periods under central group velocities except for a transverse miss control. Set the second phase to maximize the pump-on plane-wave defect near that time, with fixed additional offsets in the phase controls. The two low-frequency controls use wave numbers near .048 and no phase compensation for detuning. The mixed-scale controls include a smooth real ordinary background. Its center is the middle of the box, its spatial Gaussian width is 120 and its signed peak is given by bg. Construct the Gaussian from the periodic nearest displacement and give it identical previous and current profiles. The background evolves freely once the run starts.

## How to isolate the signal

For any measured energy Z let $D(a,b)$ be the change from launch with signs a and b attached to the two packets, holding the background fixed. Measure

$$
R_Z=[D(+,+)+D(-,+)-2D(0,+)-D(+,-)-D(-,-)+2D(0,-)]/4.
$$

The combination selects the term proportional to two first-packet amplitudes and one second-packet amplitude at cubic order. It also removes pure background and one-packet terms at any order. Store all six trajectories. Compare at 16,32,48,64,80,96,112 and 128 periods. Do not choose a favorable readout time after seeing the data.

Calculate the cubic prediction for both energies via direct finite Fourier summation in predict.cpp. Include every resonant and detuned triad with two first-packet modes and one second-packet mode. In the mixed-scale controls use the **same** prediction as for vanishing background to test its transfer without fitting. Store predictions before nonlinear measurement.

## Criteria

The six primary runs use two amplitudes at each width of 36, 72 and 120 in lattice sites. For each energy, require the maximum absolute prediction error divided by peak absolute predicted signal to be less than 1%. Also require the ratio of paired peak magnitudes after doubling to be between 7.8 and 8.2 and the predicted sign correct at the predicted peak. Report whether the corrected signal remains above half the free signal at high frequency and below 10% at low frequency. This measures the cubic response rather than the total unpaired drift.

Score nonzero controls against 1% of the larger of their own predicted peak or the matching primary peak. This avoids unstable divisions for null predictions. Report all absolute residuals and excursions relative to starting energy. The free control has zero cubic coupling and must have raw relative Q drift below $10^{-9}$. Report any unresolvable small mixed signals compared with measured free drift. The six background cases test extrapolation across sign and magnitude. A large failure here can be a genuine departure from the weak-field expansion. No long-time instability conclusion follows from finite packet measurements.

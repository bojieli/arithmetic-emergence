# Can a moving slab use a reference pulse to range an unknown transmitter?

**The single-receiver test failed in the held-out receding direction.** A synchronized reference located the transmitter within one length unit on 48 of 48 readings for each direction at rest and 48 of 48 when approaching. When the detector moved away it succeeded on zero of 48 readings. The median error there was 17.42 units for true distances of 11, 14 and 17. The prespecified requirement was at least 90% separately in each condition. A blank without the slab had the same pattern.

The reference is an extra transmission from the same fixed transmitter in a reset of the same experiment. It lets the receiver range that transmitter without knowing the other waveform. **The range estimate uses the reference alone.** This does not recover an unknown pulse shape, its amplitude or its emission time.

## What is simulated

The field is uniform over transverse positions and the five internal residues. This is an exact invariant sector of the real round 52 dynamics, since all transverse and residue shifts preserve that uniformity. Write $δ_j u_i=u_{i+j}+u_{i-j}-2u_i$. On the periodic W axis of 3,200 sites use $H=0.5$, $h=0.1$, $Δt=0.1$ and

$$
u_{n+1}=2u_n-u_{n-1}+Δt^2\left[0.25δ_1u_n+H^{-2}δ_5u_n+u_n(0.1\log\max(u_n^2,10^{-100})-1)+F_n\right].
$$

For the prepared carrier put $c^2=1+0.01H^2$, $γ=(1-v^2/c^2)^{-1/2}$ and use the two frames at zero and minus one tick of

$$
e^{-0.05γ^2(w-vt)^2/c^2}\,q(γ(t-vw/c^2)),\qquad
q''=(0.1\log\max(q^2,10^{-100})-1.1)q,
$$

with q initially one at rest. Integrate the oscillator by fourth-order Runge–Kutta. Evolve 20 time units before the trigger. The primary launch parameters are zero and 0.35. During the following 50 time units the unforced moving slab advances 17.288 units and accumulates 7.966 cycles. The stationary slab accumulates 8.492 cycles. The drive F is a spatial Gaussian of width 0.35 truncated at radius one around the fixed emitter, multiplied by a time profile and an unknown gain.

The target is **laboratory separation at the common trigger**, measured along W. The emitter stays fixed while the receiver moves. A one-way travel time therefore changes with direction. For a constant-speed nondispersive illustration with signal speed s and receiver speed v, approaching and receding times would be $D/(s+v)$ and $D/(s-v)$. The nonlinear pulses need not have a common s. Neither this formula nor a known speed enters the fit.

## Detector and calibration assumptions

The detector follows the unforced circular centroid of an energy diagnostic with centered velocity, onsite potential and both edge differences split between endpoints. It samples a linear interpolation at that location. The free center field supplies a clock by interpolating between successive positive-going zeros. Subtracting the matched free field from the driven field at that tap isolates a signal residual. This uses an externally tracked center, known trigger, a reproducible reset and matched background subtraction. It is a demanding measurement. The clock and detector are not self-contained instruments made by the simulation.

For each record mark the first absolute residual at least 1% of its record maximum and at least five detector noise standard deviations. The maximum and the next positive zero require later samples. This is retrospective. Independent Gaussian noise of standard deviation $10^{-6}$ is added after background subtraction. Each group of 48 reference readings consists of eight noise draws on each of only six physical records, three separations times two gains. No reference reading was missed.

The calibration consists of two positive-direction references at distances 8 and 20 with gain 0.03. The estimator is given those standards and the motion and background condition for choosing a fit. For measured cycle age a it returns

$$
\hat D=8+12\frac{a-a_8}{a_{20}-a_8}.
$$

This is an empirical ruler. The wave model supplies the experiments and the initial boosted profile. No assumed propagation speed, Lorentz correction, test position, sign, gain or payload identity is used to decode. Without length standards the clock alone gives no absolute distance. On the moving carrier the two anchor ages were 0.813 and 2.487 cycles. For a true separation of 14 and gain 0.01, the noiseless reference gave 14.06 ahead and 31.42 behind. The negative-direction ages can lie beyond the forward calibration interval.

## Unknown pulses and the blank control

The reference is an eight-tick half sine. Test gains 0.01 and 0.05 were withheld. In the three successful carrier conditions both gains individually had 24 of 24 readings within one unit. The two gains both failed every receding trial. The unknowns were a single kick, an eight-tick half sine delayed by 20 ticks, a sign-changing 24-tick chirp and one seeded 30-tick random sequence. Each is a separate reset at the same location with the same gain as the reference.

Feeding the unknown arrival directly into the frozen reference calibration gave 131 and 134 successes out of 192 at rest, 136 approaching and zero receding. In the approaching condition the isolated kick and the random sequence each gave 48 of 48, the chirp 40 of 48, and the delayed pulse zero of 48. This tests four specific waveforms, without a guarantee over arbitrary waveforms. The noiseless reference decisions also split six of six versus zero of six, so additive noise does not explain the directional failure.

Remove the slab entirely, retaining the same nonlinear update, drive, external detector trajectory and externally supplied free clock readings. Recalibrate the two known anchors on this blank. The reference again passes every rest and approaching trial and fails every receding trial, with median receding error 22.65. A further raw-tick calibration gives the same pass counts. The evidence provides no requirement for the slab as a clock for this ranging task.

## Exploratory controls after observing the failure

* Repeat with opposite receiver motion, matching the signed trigger separation in each new preparation. Take the earlier cycle age of the two references and use the original positive-motion fit. Both unknown directions now give 48 of 48 within one unit. The blank and raw tick controls do too. This uses two matched experiments with opposite velocities. It does not resolve the original single-observer ambiguity.
* On the carrier-present records, recompute age from the actually perturbed local field at the saved center and refit the anchors the same way. All 24 noiseless test pilots have valid crossing brackets. The largest change of a distance estimate is 0.00111. This check still uses the saved trajectory and a matched free record for signal detection.
* If the trigger is unknown and only one arrival timestamp is retained, changing the putative launch timestamp can compensate any proposed travel-time change. In the stationary gain-0.01 records, the reference ages at 11 and 17 differ by 1.308 cycles. Shifting the assumed launch time by that amount makes their single timestamps interchangeable. This ambiguity applies to the timestamp summary, without claiming complete histories coincide.

Run `python3 run.py` with a C++17 compiler. It checks `protocol.sha256`, executes the CPU simulation and writes `results.json`. The local prospective plan is `protocol.md`. The additional controls are in `extension.md`. The primary outputs were unchanged after adding the perturbed-clock check, and the complete output repeated byte for byte locally.

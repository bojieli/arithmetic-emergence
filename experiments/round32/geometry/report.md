# Can two dispersive pulses calibrate a winding and energy measurement?

The observer recovered all 135 winding magnitudes and a median relative energy error of 0.0289% with noiseless readings, even with an unknown separation and a fixed relative clock offset. Correcting the separation while neglecting the offset left 56 correct magnitudes and 11.58% median energy error. Reversing the internal winding leaves these observables invariant, so its sign remains unknown.

## Measure the baseline

Two detectors straddle a midpoint station. Their separation L is 0.375, 0.625 or 0.875 in simulation units. The midpoint and left clocks agree. The right clock reads true time plus b, either zero or 0.125. All clocks have the same rate. Assume a separate calibrated linear probe on this same grid. Its dispersion with $m=16$ sites per length unit is

$$
ω(k)^2=1.3+[2m\sin(k/(2m))]^2.
$$

Launch two separate right-moving probe packets centered at wave numbers 0.7 and 3. Their central angular frequencies are about 1.338 and 3.205. Each field is the sum of $a(k)\exp[i(kx-ω(k)t)]$ over 241 equally spaced modes within 0.3 of the center. The Gaussian spectral amplitude has standard deviation 0.05. Numerically integrate the intensity time centroid at each endpoint from −250 to 250 in steps of 0.5. Doubling the mode density and halving the time step changes the delays by less than $2\times10^{-14}$. These are broad overlapping pulses. Time centroids demand long records and sufficient signal precision.

Write $s(k)=1/ω'(k)$. Changing integration variable from wave number to frequency weights spectral intensity by $|a(k)|^2s(k)$ in wave number coordinates. The translation phase contributes group delay $Ls(k)$, so the full-packet centroid slowness is

$$
S=\frac{\int |a(k)|^2s(k)^2\,dk}{\int |a(k)|^2s(k)\,dk}.
$$

The two numerical S values are 1.91855 and 1.07473. For delays $D_i=LS_i+b$ recover $L=(D_1-D_2)/(S_1-S_2)$ and $b=D_1-LS_1$. One delay alone leaves a continuous ambiguity when b is unknown. Substituting carrier slownesses produces 0.795% relative spacing error even without noise. The finite-bandwidth prediction agrees with measured centroids to numerical precision under this matched calibration. Independent delay noise of standard deviation σ induces spacing error with standard deviation $\sqrt2 σ/|S_1-S_2|$. Nearly equal slownesses would be a poor choice.

## Recover winding magnitude and energy

The nonlinear target is a distinct field simulated using the round 31 single-harmonic solver. Its spatial second difference has spacing $1/m$ and its onsite force is $-(C_r-0.1-0.1\log|u|^2)u$, where

$$
C_r=1.3+[2m^2\sin(πr/(12m^2))]^2.
$$

At nominal time four the midpoint records amplitude X and estimates angular frequency f by the phase increment over half a time unit centered there. The endpoint phase difference p uses the left field at true time four and the right field at true time $4-b$. For the traveling Gaussian with local phase $ft-qx$ this gives $p=qL+fb$ modulo $2π$. Enumerate

$$
q=(p-f\hat b+2πj)/\hat L,\qquad W_r^2=C_r-0.1\log X^2
$$

for integers j from −2 to 2 and winding magnitudes r from 0 through 5. Select the pair minimizing $|f-\sqrt{W_r^2+q^2}|$. Estimate normalized energy by $X^2\sqrt{W_r^2+q^2}(W_r^2+0.05)/W_r$. This traveling-profile relation is approximate on the grid. Compare against the directly summed nonlinear field energy with the round 31 normalization. The largest fractional energy drift was $5.69\times10^{-9}$.

Use five signed labels 0, 1, −2, 3 and 5, velocities −0.6, 0.2 and 0.8 and launch amplitudes 0.5, 1 and 1.5 at each baseline. The decoder receives neither the launch parameters nor the true baseline or offset in the two-pulse test. The target states are prepared Gaussian profiles at a known passage time. The setup assumes spatial alignment and a calibrated field normalization.

## Noise and a calibration failure

For b of 0.125, independent delay errors of standard deviation 0.005 and single-sample phase and log-amplitude errors of standard deviation 0.001 give 3,961 correct magnitudes in 4,050 trials. Median spacing error is 0.902%, median absolute energy error relative to truth is 0.544%, and the 95th percentile energy error is 3.21%. With L and b supplied exactly, the same field noise gives all 4,050 correct and 0.154% median energy error. These are 30 synthetic noise draws per configuration. Separate matched-noise runs at the three increasing baselines recover 1,278, 1,329 and 1,344 of 1,350 respectively. The short baseline amplifies phase errors when dividing by L.

With delay, phase and log-amplitude noise each at 0.001, the two-pulse decoder recovers 4,050 of 4,050. An additional unmodeled delay of 0.01 in the second channel drops that to 3,680. A delay of 0.05 leaves 1,800. Two measurements determine two parameters exactly and cannot diagnose an extra channel bias. A third simulated packet at wave number 1.4 provides a consistency check. Its delay should equal $wD_1+(1-w)D_2$ with $w=(S_3-S_2)/(S_1-S_2)=0.25705$. The maximum numerical mismatch is below $7\times10^{-15}$. Under independent Gaussian timing noise of standard deviation 0.001, the residual has standard deviation 0.001272. A three-standard-deviation test has a calculated false alarm rate of 0.27% and detection probability of 99.77% for a bias of 0.01 in channel two. For a bias of 0.001 its detection probability falls to 0.80%. This flags inconsistency without identifying which channel is biased.

Run `python3 run.py` with a C++17 compiler to regenerate `results.json`. Arrays of errors give median, 95th percentile and maximum. The experiment shows how calibrated signal travel can supply a missing baseline. The assumed linear probe, known grid scale and clock rates are external inputs. It does not derive geometry from the nonlinear signal alone.

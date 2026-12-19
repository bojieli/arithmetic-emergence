# Can signal dispersion make two imperfect clocks appear reciprocal?

Yes. In one simulation the same pair of clocks gave a discrepancy of 0.003743 in the two Doppler ratios with one pulse spectrum and less than 0.000001 with a deliberately tuned spectrum. This is an example of cancellation. A test across several spectra is more discriminating.

## Measured clock inputs

The script embeds the 20 measured pairs of mean charge-centroid speed v and relative phase rate R from round 21, launch speed 0.8, step h/32, original boost preparation. The relative rate compares the moving clock with a resting clock of the same harmonic. Each pair was measured over eight time units. We extrapolate constant speeds and constant rates throughout the communication experiment. This assumes those measured averages persist. The longest pulse flight lasts about 183 units, beyond the original observation. A separate control replaces the measured R by $\sqrt{1-v^2}$ for harmonic zero while keeping its measured speed.

Use independent one-dimensional linear signal fields. There is no new interaction term in the nonlinear clock equation. Emission is an externally prepared packet and the detector passively samples it. The model omits recoil, antenna response, finite detection time, timing noise and changes in the moving source's pulse spectrum. All launches use the same lattice-frame pulse for the selected spectrum. The observables are ratios of timing-pulse repetition frequencies, rather than carrier frequencies.

## Propagation and detection

The resting clock sits at zero and the other starts at separation 25 and moves away at v. Every emission launches a separate right-going signal in a coordinate oriented toward its receiver. Thus the signal heading back to the resting detector uses the reflected coordinate. The wave equation and directed dispersion are
$$
\ddot f_j=(f_{j+1}-2f_j+f_{j-1})/h^2,
\qquad \omega(k)=2\sin(kh/2)/h .
$$
The signed branch directs every component toward positive positions. At emission each mode has amplitude $a_k=\exp[-(k-k_0)^2/(2\sigma^2)]$ and time derivative $-i\omega(k)a_k$. We propagate the modes by their exact phases and sum the field at the receiver through time 300. For receiver speed b and separation D at emission, the complex signal is
$$
f(D+bt,t)=\sum_k a_k e^{ikD-i[\omega(k)-kb]t}.
$$
The continuous readout between sites is trigonometric interpolation. A complex signal can use two real quadratures. The detector selects the largest intensity over the full time record. This times a packet peak and gives no earliest-arrival claim.

For a moving source the emission times are 0 and $4/R$, b is zero and D equals $25+v t_{\mathrm{emit}}$. For a moving detector, emission times are 0 and 4, b equals v and D follows the same formula. Each pulse is a separate run to eliminate overlapping peaks. Let ΔT be the difference of arrival times, each calculated as emission time plus measured flight time. The moving-source ratio is $D_S=4/\Delta T_S$ and the moving-receiver ratio is $D_R=4/(R\Delta T_R)$. With continuum unit-speed propagation these become $R/(1+v)$ and $(1-v)/R$.

## Mesh and bandwidth tests

Across the four fixed harmonics 0, 1, 3 and 6, the largest absolute difference $|D_S-D_R|$ for a zero-centered pulse with spectral amplitude width 0.2 fell from 0.116054 to 0.026298, 0.013011 and 0.003743 as the spacing fell from 1/2 to 1/4, 1/8 and 1/16. At width 0.4 the endpoint values were 0.116527 and 0.003676. The near-cutoff clock with r = 58 at the finest spacing retained a discrepancy of 0.235118 at width 0.2. This agrees closely with the earlier analytic-link result.

At carrier 2 and width 0.2 the maximum over the four fixed harmonics fell from 0.135858 to 0.001780. At the finest spacing this looks better than the lower-frequency pulse. The ideal-clock control tells a different story. At that spacing, replacing the rate of the zero harmonic by its exact relativistic value leaves a discrepancy of 0.0000230 for carrier zero and 0.002330 for carrier 2. The high-frequency signal alone introduces a substantially larger discrepancy. Its sign can offset clock error.

As an exploratory stress test, hold r = 6, h = 1/16 and width 0.2 fixed. The earlier ideal-link discrepancy is 0.00376593. For a propagated pulse, carrier zero gives 0.00374347 and carrier 2 gives 0.00149231. Searching between 2 and 3 by twelve bisections gives carrier 2.577392578125 with discrepancy $5.90\times 10^{-7}$. We explicitly selected this last carrier for agreement. It provides a counterexample to using one spectral test as evidence of universal timing.

## Reproduction

Run python3 run.py with a C++17 compiler. We used a periodic box of length 1024, wave numbers within eight spectral widths and inside the first Brillouin zone, and exact temporal propagation. Peak finding uses a coarse interval of 0.25 and 44 ternary refinements around the largest coarse sample. Repeating eight configurations at length 2048 changed flight times by at most $2.85\times10^{-6}$. Every recorded peak exceeded 0.28 of the initial central intensity and every initial receiver intensity was below $1.4\times10^{-11}$. The 96 regular configurations required 384 propagated pulses, with another 48 pulse propagations used in tuning. The results file retains the regular runs and the last tuning point. No observations of the physical universe enter the experiment.

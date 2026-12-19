# Can a common prescribed geometry explain two finite clocks?

Flipping the sign of a clock leaves its initial energy unchanged. During a weak wave encounter the sign-corrected clocks gave different readings. For two extended clocks, a common prediction for opposite polarities misses over 99.9% of the induced change in the source-subtracted projected waveform. **The absolute changes are small** at about 10 and 24 parts per million of the respective free clock norms. The dominant response in this readout is consistent with a coherent field interaction.

## One operational test beyond dispersion

A time-dependent mass and a conformal change of scales can give identical linear dispersion. Add a finite nonlinear clock C and an independently prepared weak disturbance S. Let U denote evolution and define the measured channel
$$
H(C,S)=U(C+S)-U(S).
$$
If S defines a single external geometry for both clock polarities and the clock equation on that geometry is odd under sign reversal, uniqueness requires $H(-C,S)=-H(C,S)$. This holds with tidal gradients and finite-size effects. It also holds if the external metric is conformal. It assumes faithful additive subtraction, an odd clock channel and geometry independent of probe sign. The source and clock need not be dynamically separable in the actual wave rule.

The real update on the arithmetic graph is
$$
\delta_t^2 u=\Delta_G u-u+0.2u\log |u|.
$$
The clock and source are both constant in the hidden residue. This sector reduces exactly to the ordinary three-dimensional lattice because Y permutes residues. For the full field decompose the positive- and negative-clock launches as $U(S\pm C)=B\pm D$. The equation for B contains the force $[F(B+D)+F(B-D)]/2$ with $F(x)=0.2x\log|x|$. Even if $B=U(S)$ at a given tick, this differs from $F(B)$ when the two fields overlap. In particular, for $0<B<D$, the difference is positive by strict convexity of $x\log x$ on the positive axis and odd extension. Thus a clock can alter the source component. The test distinguishes this interaction from the prescribed, sign-independent channel hypothesis. It cannot rule out a metric jointly sourced by interacting fields, a different detector map, or an additional smaller geometric contribution.

## Finite-size clocks and controls

Prepare both starting slices identically. Use clocks $C=A e^{-R^2/20}$ supported within radius 12 with amplitudes A of 1 and 0.4. The source $S=e\exp(-r^2/8)$ is supported within radius five, centered 20 sites away along W. There are no shared initial sites or adjacent supports. All quadratic edge terms and even local potentials are identical under reversal of the clock, at fixed A. The different clock amplitudes themselves have different energies. The initial support and pulse shapes were recorded in the local pre-analysis plan.

Evolve on a periodic cube with side 120 and step 0.2 to time 80. Use either central field or projection onto the initial Gaussian profile within radius 12. Define sign-aligned outputs $p=H(C,S)$ and $n=-H(-C,S)$ and let f denote the positive free reading. For every common waveform prediction, the smallest root-mean-square error over the two launches is $\|p-n\|/2$, attained by their mean. Divide by $\sqrt{(\|p-f\|^2+\|n-f\|^2)/2}$ for a lower bound relative to the measured change. The source-free null has undefined relative error. Use cubic interpolation of upward crossings and compare the last shared crossing index before the stated cutoff.

At $e=0.003$ the measured free projected periods were 5.42638 and 5.08652. At the final common crossing through time 80 the larger packet showed time shifts +0.00000969 and −0.00000980 for its two polarities. The smaller packet gave +0.00002818 and −0.00002571. The polarity-averaged shifts were −0.000000055 and +0.00000124. These small averages do not identify a common rate. The waveform error bounds were 99.956% and 99.945%. For central readings they were 99.319% and 99.020%. Using the unsubtracted projections instead reduces the bounds to 94.21% and 92.59%, and greatly reduces the absolute projected changes. Raw data also contain the source. This detector dependence makes a unique clock-delay interpretation unwarranted.

The projected changes shrink with decreasing source strength. At 0.00003 they are about $8.64\times10^{-8}$ and $2.27\times10^{-7}$ of free waveform norms. The signed crossing shifts are sensitive to discretization. For the unit packet and e=0.003, decreasing time step from 0.2 to 0.025 at unit spacing changes the positive shift from $9.69\times10^{-6}$ to $5.03\times10^{-6}$. At time step 0.05 refining W spacing from 1 to 0.25 changes the shift from $4.98\times10^{-6}$ to $8.52\times10^{-6}$. The lower bound for the projected waveforms stays above 99.9% in those controls. Refinement changes the microscopic rule. The pre-contact check at the center is exact. The first arrival from the nearest nonzero source site is bounded by one graph edge per tick. Reversing both preparations reverses both measured fields exactly. Sides 80 through 160 gave consistent reported waveform bounds. Increasing separation to 25 and 30 reduced the signal.

For the nominal test at least 99.4% of the measured near-field weight $u^2+[(u_n-u_{n-1})/\tau]^2$ inside radius 12 remained inside radius 8. This local diagnostic cannot bound radiation beyond radius 12 or establish long-term stability.

## Reproduction

Run `python3 run.py` to analyze `base.gz` and `more.gz` with assertions. Local reanalysis was byte-identical. For fresh GPU traces use `bash launch.sh` then `bash more.sh` on the assigned cloudml host with GPU index 2. An initial attempt to evaluate log of the squared field underflowed on extremely small wave tails and was discarded. The saved traces use the algebraically equivalent $2\log|u|$ for nonzero entries and zero force at zero. Analysis requires all expected times.

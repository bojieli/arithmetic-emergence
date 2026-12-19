# Can one source predict the phase and travel response of another probe?

A single changing onsite coefficient predicts both measurements across four transverse modes. If each mode is treated as an independent clock of fixed internal construction, a common factor multiplying their frequencies fails. If these same modes are spatial harmonics, a common conformal change of scale reproduces the measurements exactly at the level of the dispersion model. These data alone cannot distinguish that interpretation from an ordinary change of the local restoring force.

## Preparation and held-out probes

Use the explicit real wave on the periodic 10 by 10 by 5 by 9 graph. In time steps of 0.2 the update is
$$
U_{n+1}=2U_n-U_{n-1}+0.04(\Delta_G U_n-U_n+0.1U_n\log U_n^2).
$$
The six edges advance or reverse X, Y and W. Advancing Y adds x to z modulo five. Prepare a transverse-uniform background on both starting slices of the nine-site W ring,
$$
U(w)=0.5+1.5\exp[-\operatorname{dist}(w,0)^2/2].
$$
The reference starts at 0.5 everywhere. Both evolve freely. The source is a changing axial excess extended across the transverse graph. There is no imposed gravitational source.

For a transverse eigenvector of the negative transverse Laplacian with eigenvalue K, the exact infinitesimal response is
$$
v_{n+1}=2v_n-v_{n-1}+0.04[\Delta_W v_n-(s_n(w)+K)v_n],
\qquad s_n=0.8-0.1\log U_n^2 .
$$
The smallest sampled absolute background is 0.00451. At a zero the derivative of the log force would be singular.

Use the uniform mode $K=0$ for calibration. The three held-out modes are $(-1)^x$, $(-1)^{x+y}$ with K equal to 4 and 8, and
$$
S=V(x)\sin(2\pi z/5),\qquad K=1.03355201086 .
$$
Power iteration on a five-site matrix gives V. The two Y edges contribute $2\cos(2\pi x/5)V(x)$, making this mode sensitive to the hidden shift. Its signed residue mean vanishes. Measuring it requires a sensor that resolves the internal pattern.

## Calibration and the ambiguity in a geometric description

At every site and tick estimate s by changing the current background uniformly by $\pm10^{-5}$, leaving the previous slice fixed, and differencing the one-step outputs. If the measured derivative is b, then $s=(2-b)/0.04$. Let r be the corresponding coefficient on the reference history. These calibrations use the full background history, with no observations of held-out modes. This is a conditional response prediction.

A calibrated model in which the reference squared clock gaps $r+K$ all scale by one common factor uses
$$
N^2=s/r,\qquad q_{\rm fixed}=N^2(r+K).
$$
The axial link coefficient stays one as measured directly from the neighbor update. A model with additive change gives $q_{\rm add}=r+K+(s-r)=s+K$. Each replaces the coefficient of v in the same axial recurrence. At the initial source center the inferred ratio of lattice-corrected frequency gaps is 0.83941 for K zero, 0.92705 for the hidden mode, 0.97152 for K four and 0.98437 for K eight. The gap here is $2\sin(\omega\Delta t/2)/\Delta t$ for an instantaneously frozen uniform patch.

There is a second interpretation. If K represents transverse spatial momentum squared, allow a common length scale A along all axes in a dispersion relation
$$
\widehat\omega^2=N^2[r+(K+\widehat k_W^2)/A^2].
$$
Set $A=N$. The axial links are unchanged and this expression equals $s+K+\widehat k_W^2$ identically. Inserting these coefficients in the discrete recurrence produces identical histories. The equivalence concerns this coefficient model. A wave equation derived from a spacetime action can also have derivatives of the metric and field normalization terms. No such action, curvature equation or independent standard of proper time is inferred.

## Finite-time observations

For phase, combine two real quadrature launches into a complex signal. Start uniformly along W with $v_0=1$ and $v_{-1}=\exp[-2i\arcsin(0.1\sqrt{r_0+K})]$ for the same reference $r_0$ in all histories. Unwrap the phase at W zero. For travel, set $v_0$ to a unit impulse at W equal to −2 with zero previous slice. At W equal to +2 record the waveform and its squared-amplitude time centroid through a stated cutoff. Report shifts against the reference.

For the hidden probe through tick 20, the source shifts phase by −0.31649 radians and the detector centroid by +0.08615 model time units. Common scaling of fixed gaps predicts −0.66523 and +0.16724. The waveform error is 27.76% of the actual waveform norm. Across all modes and windows the additive calibration has relative waveform error below $1.12\times10^{-8}$.

The first nonzero impulse arrival remains tick four. The centroid is a finite-window statistic of a dispersive wave on a short ring. For the hidden probe its shift is +0.00145 through tick 12 and −0.13575 through tick 32. The sign change illustrates why the tick-20 delay cannot be read as an invariant gravitational time delay. The phase measurement also describes a spatially extended wave in an evolving background. No stable localized proper-time clock was used.

## Numerical controls

Run `python3 run.py` to regenerate `results.json`. For the hidden mode a separate calculation evolves all 450 x,z,w values in the exact y-independent subspace with the full nonlinear force. Projecting onto S and differencing launches of opposite amplitude $10^{-6}$ gives relative waveform error $1.18\times10^{-9}$ or less and maximum phase error below $4.2\times10^{-10}$ radians over 32 ticks. The file includes amplitudes $10^{-4}$ and $10^{-5}$, windows of 12, 20 and 32 ticks, and full phase and detector traces. Repeated runs gave identical JSON.

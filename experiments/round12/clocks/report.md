# Do moving signal clocks slow down at the relativistic rate?

At 60% of the long-wave sound speed, special relativity with that limiting speed predicts a clock rate of 0.8 relative to rest. At wavelength 128, a moving transverse clock gives 0.80085 and a fixed-length longitudinal clock gives 0.64108. Imposing a 20% length contraction on the longitudinal arm brings its rate to 0.80135. At wavelength four, that same contraction gives 1.0500 while the transverse clock gives 0.99616. One prescribed length correction cannot synchronize all these clocks.

## Fixed equation, external apparatus

Keep the period-12 graph, unit edges and $i\dot\psi=-\Delta\psi+(|\psi|^2-1)\psi$. The background is at rest with density one. Use neutral perturbations varying in X and W. On this subspace the central period is invisible. The small-amplitude dispersion and long-wave acoustic speed are
$$
K=4\sin^2(k_x/2)+4\sin^2(k_w/2),\qquad
\Omega=\sqrt{K(K+2)},\qquad c=\sqrt{2}.
$$
A narrow pulse travels at the group velocity $\nabla_k\Omega$, whose components are $2(K+1)\sin k_j/\Omega$. The coordinate time used in the equation is supplied.

The ideal clock moves along W at $u=\beta c$. One tick is a round trip between markers with rest separation L = 1024. A marker immediately relaunches a narrow pulse with the chosen wave-vector magnitude $k=2\pi/\lambda$ in the lattice frame. This assumes active preparation, external marker trajectories and zero turnaround delay. No reflecting material or detector is simulated. Passive moving reflectors could change the wavelength. Each clock is compared with its own rate at rest.

## Predictions without fitting

Let v be the axial group speed at k. At rest the round-trip time is $T_0=2L/v$. Take the moving longitudinal separation to be aL. Time to catch the distant marker is $aL/(v-u)$, with $aL/(v+u)$ on return. For a transverse arm keep separation L and tilt the launch until the W component of the group velocity is u. The outward and return rays have opposite X components of magnitude g and equal W components. The rates are
$$
R_{\parallel}=\frac{T_0}{T_{\parallel}}=\frac{1-u^2/v^2}{a},
\qquad
R_{\perp}=\frac{g}{v}.
$$
The low-frequency limit gives $v\to c$ and $g\to\sqrt{c^2-u^2}$. With lengths fixed the longitudinal clock therefore runs at $1-\beta^2$ and the transverse one at $\sqrt{1-\beta^2}$. Requiring agreement selects $a=\sqrt{1-\beta^2}$ in that limit. It does not derive a physical mechanism for shrinking a rod.

For finite wavelengths the ratio needed to equalize clocks is $a=(1-u^2/v^2)v/g$. At $\beta=0.6$ this is 0.80050 at wavelength 128, 0.82444 at 16, and 0.85330 at eight. The transverse rate itself varies with frequency. No single a can give both orientation and frequency independence for this preparation. At $\beta=0.8$ the wavelength-128 longitudinal and transverse rates are 0.60320 and 0.60183 after imposing the target contraction of 0.6. Each of the six wavelengths has unit relative rate at rest.

## Numerical wave check

The ray calculation covers 24 combinations of speed and wavelength. For an independent finite-width check at $\beta=0.6$ we propagated 36 packets under the exact linearized dispersion in an 8192 by 8192 periodic domain. For each of three wavelengths (128, 16 and 4) we tested both legs of the fixed-length longitudinal and transverse arms at three spectral widths. Each packet starts at the origin of its leg. A complex positive-frequency density amplitude with Fourier coefficients $a_k$ evolves by multiplying by $\exp(-i\Omega t)$. Its real part solves the linearized density equation. We omit the zero mode. We use the complex envelope intensity for tracking, with Gaussian spectral intensity of standard deviation σ in each coordinate truncated at roughly seven standard deviations. To avoid reconstructing the entire square, we compute the first circular moment of intensity from $\sum_k a_k\bar a_{k+\delta e_j}$, where $\delta=2\pi/8192$. The argument divided by δ gives the packet center modulo the box. Predicted displacements are below half the box width.

At each predicted meeting time we compared that center with the moving marker. The maximum miss divided by L was 1.873%, 0.4642% and 0.1158% at σ = 0.006, 0.003 and 0.0015. Narrowing the spectrum increases the spatial extent of the clock signal. The last initial intensity width is about 333 sites. These tests check the ray approximation using finite wave fields. They do not measure a localized detector's timing resolution or the dynamics of a material apparatus. Run python3 run.py for the full output in results.json using only the standard library.

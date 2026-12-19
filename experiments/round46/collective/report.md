# Does a crowd of sources create a common clock rate?

Increasing the number of active sites from 500 to 32,000 at fixed density makes the measured phase shift more reproducible. The discrepancy with common scaling of fixed clock gaps persists. At the largest size, the hidden probe waveform differs by 7.36% from that prediction. Averaging just the onsite restoring coefficient gives 0.077% error over the same interval.

## Random preparation in all dimensions

Take x, y and w periodic with equal length L of 10, 20, 30 or 40, and z modulo five. Edges advance X, advance Y with $z\mapsto z+x$, or advance W, and include their inverses. The full graph therefore ranges from 5,000 to 320,000 sites. Set both starting slices to 0.5 with a random sample of distinct sites raised to 2. Use eight seeds for every size. We couple preparations by using the same seed for the fixed-count and fixed-density samples. Density is 10% in the main test. The dilution control retains 500 active sites as volume increases. These are initial local disturbances with no restriction on subsequent overlap or interaction.

At step 0.2 evolve the full field and its exact infinitesimal response
$$
U_{n+1}=2U_n-U_{n-1}+0.04(\Delta_G U_n-U_n+0.1U_n\log U_n^2),
$$
$$
v_{n+1}=2v_n-v_{n-1}+0.04(\Delta_G v_n-s_n v_n),\quad s_n=0.8-0.1\log U_n^2 .
$$
No translational symmetry is enforced on the evolution. The derivative requires nonzero U. Over the 24-step tests the smallest sampled absolute field was about $1.63\times10^{-9}$. Results describe a mathematical tangent probe, and a finite-amplitude probe near a zero can behave differently.

## Three independent launches

Select graph Laplacian eigenvectors S with $-\Delta_G S=KS$.

- The uniform vector has K zero.
- The hidden probe $V(x)\sin(2\pi z/5)$ has K about 1.033552. V is the five-periodic positive eigenvector found by power iteration using X hopping and the two Y phases. This readout requires internal resolution.
- The alternating visible mode $(-1)^x$ has K four.

For each launch use $v_0=S$ and $v_{-1}=S\exp[-2i\arcsin(0.1\sqrt{r_0+K})]$, where r is the coefficient history for the undisturbed spatially uniform background. Complex arithmetic keeps track of two real quadratures. Measure the projected waveform $q_n=\langle S,v_n\rangle/\langle S,S\rangle$ and its unwrapped phase relative to the undisturbed launch.

We compare two scalar recurrences with the same initial quadratures. Both use the spatial mean $\bar s_n$ measured on the same evolving background. Both are identical for the uniform calibration mode. For the held-out probes the proposed squared gaps are
$$
\text{additive}\quad K+\bar s_n,\qquad
\text{fixed-gap scaling}\quad (K+r_n)\bar s_n/r_n .
$$
These are conditional predictions using the background history. The exact projected recurrence uses the additive coefficient plus the residual force
$$
-\frac{\langle S,(s_n-\bar s_n)v_n\rangle}{\langle S,S\rangle}.
$$
This correlation term limits the averaging approximation. Increasing the volume alone need not send the correlation to zero. At tick zero the uniform projected coefficient is fixed exactly by the population count. For random samples the expected hidden-mode projection of the initial coefficient is the same additive shift by exchangeability.

## Measured differences

At 24 ticks the relative error is the Euclidean norm of the projected complex waveform difference divided by the observed waveform norm. All reported averages use eight runs unless indicated otherwise.

- For the hidden mode, going from 500 to 32,000 excited sites at constant density changes the fixed-gap error from 7.49% to 7.36% and additive error from 0.213% to 0.077%. Phase-shift standard deviation across placements falls from 0.00230 to 0.00025 radians.
- At the largest size hidden phase shifts average −0.15512 radians. Fixed-gap scaling predicts −0.28936 and the additive approximation −0.15357. The alternating mode gives 18.85% versus 0.045% waveform errors. For the uniform launch the two forecasts coincide with 0.085% error.
- Holding just 500 excitations in the largest volume reduces the hidden shift to −0.00063 radians. Agreement in an increasingly empty volume would be weak evidence for a universal response.
- At 18 ticks on the largest graph, no radius-18 dependency neighborhood reaches its own periodic image along x, y or w. Hidden waveform errors are already 5.23% versus 0.043%. The hidden cycle always remains finite. Later measurements can include finite-volume effects.

## Limits on interpreting clocks

Monitor the fraction of the tangent norm squared still in the initial spatial mode, $|q_n|^2\langle S,S\rangle/\langle v_n,v_n\rangle$. For the largest fixed-density graph the hidden mode retains at least 99.5% on average through tick 24. A longer diagnostic using seed one on side 20 reaches a minimum of 93.7% through tick 192 for the hidden mode and only 29.5% for the uniform mode. The background remains bounded in these sampled finite runs. Long-term stability and independent localized clocks have not been established.

This tests the common scaling of fixed gaps in an evolving random state. A conformal dispersion model where K represents spatial momentum can reproduce an additive coefficient, as in round 43. The observations do not establish gravity or exclude different large-scale collective states.

Run `python3 run.py` with a C++17 compiler named `c++`. The script compiles `sim.cpp` temporarily and writes `results.json` with seed statistics, dense and empty uniform controls, and long-run diagnostics. Two runs gave identical JSON on this machine.

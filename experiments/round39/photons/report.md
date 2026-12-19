# Does the reconstructed scalar wave rule support ordinary light?

**The rule fails two independent tests for a vacuum photon.** No stationary background provides a stable, regular linear wave theory. And on a spatially homogeneous background, an ordinary wave of fixed momentum has a single scalar amplitude. Electromagnetic waves would require two independent transverse polarizations. These tests concern elementary disturbances. They leave open collective modes of a different phase.

## The update and the long-wavelength test

Use the real field from round 38. The three moves advance x, advance y while adding x to the central label z, or advance w. Include their inverses. The original periods in x, y, z and w are 10, 10, 5 and 9. With the positive graph Laplacian $L=6I-A$ and step $τ=0.2$, the update is

$$u_{n+1}-2u_n+u_{n-1}=τ^2[-Lu_n-u_n+0.1u_n\log u_n^2].$$

The logarithmic term vanishes at zero by continuity. To test behavior on large scales keep the microscopic tick and couplings fixed. Increase the ordinary spatial periods through 10, 20, 40, 80 and 160, with z period fixed at five. The neutral sector is independent of z. In this sector a Fourier wave has $λ(k)=4\sum_i\sin^2(k_i/2)$ for the three ordinary directions. A linear control with squared mass m² has

$$\omega(k)=\frac{2}{τ}\arcsin\left(\frac{τ}{2}\sqrt{λ(k)+m^2}\right).$$

Removing the logarithm alone gives m² of one. Removing the remaining onsite force as well gives a gapless scalar with $ω/|k|$ tending to one. At axial period 160 these controls have group speeds 0.03943 and 0.999815 respectively. The second control shows what a successful speed test looks like. Its scalar polarization still fails the electromagnetic test.

## Why no stationary vacuum works

At zero the onsite restoring force divided by a nonzero uniform displacement ε is $1-0.1\log ε^2$. This diverges as ε approaches zero. There is no finite derivative from which to infer a small-signal photon dispersion. The amplitude-dependent ratio cannot be treated as a constant mass.

For **any** nonzero static pattern q, including one with zeros, $u_n=f_nq$ is an exact invariant family. Substitution and the static equation cancel all spatial terms and give

$$f_{n+1}-2f_n+f_{n-1}=0.1τ^2 f_n\log f_n^2.$$

Linearizing this single equation at one gives exponential growth rate $2\operatorname{asinh}(τ\sqrt{0.2}/2)/τ=0.447065$. Starting both frames at $1+10^{-7}$ produced an offset of 0.002387 by time 24. Even a patterned equilibrium has this unstable amplitude direction.

## What actual finite waves do

Initialize two identical frames at $u=A\cos θ$ with $θ=2π(j+0.1234)/N$. For an axial wave j is x. For a diagonal wave j is the sum of x, y and w. Each case reduces exactly to a periodic line with the second difference multiplied by one or three. Integrate 400 ticks. Estimate a first-period frequency from two successive downward zero crossings of the fundamental cosine coefficient with linear interpolation. This is a transient frequency estimate because the waveform changes.

At axial periods 40, 80 and 160, unit amplitude gave 1.0492, 1.0407 and 1.0386. At amplitude $10^{-6}$ the frequencies were 1.9775, 1.9728 and 1.9717. By comparison the gapless linear control at period 160 has exact frequency 0.03927. These finite-amplitude observations support the analytic diagnosis. They do not define a linear mass gap.

An independent check uses the first step. In the densely sampled limit the fundamental and third cosine coefficients of $\cos θ\log\cos^2 θ$ are $1-2\log 2$ and $1/2$. Thus the first-step projected stiffness tends to $λ+1-0.1(\log A^2+1-2\log 2)$ and the third-harmonic amplitude divided by A tends to 0.002. At 160 sites the third-harmonic ratio was 0.00199997 at all three amplitudes, including 0.01. By tick 60 the maximum ratio reached 0.237 at unit amplitude. The two linear controls gave first-step ratios below $10^{-13}$. The JSON field omega0 converts first-step stiffness to an equivalent oscillator frequency. Only the linear controls have that exact dispersion.

## Polarization and hidden labels

In the central-neutral sector each spatial momentum has a single scalar coefficient per time frame. Two initial frames give a position and a velocity. They do not give two independent oscillators. At momentum along w, a quarter turn in the x and y plane fixes a neutral scalar wave. A transverse vector rotates its two components. Taking the scalar gradient gives a longitudinal vector. In a midpoint Fourier convention let $K_i=2\sin(k_i/2)$. The transverse projector $I-KK^T/|K|^2$ annihilates the gradient and preserves two orthogonal transverse test vectors. Nine numerical checks across three sizes confirmed these statements to $10^{-12}$. This vector comparison supplies extra degrees of freedom only as a control.

Could the other central labels provide missing low-energy partners? In sector r the x and y shifts U and V commute up to a phase $e^{±2πir/p}$. They have no common momentum eigenvector for nonzero r modulo p. For a normalized field f,

$$2|\sin(πr/p)|=\|(UV-VU)f\|≤2(\|(U-I)f\|+\|(V-I)f\|)≤2\sqrt{2\langle f,Lf\rangle}.$$

This gives a strictly positive spatial stiffness floor at fixed p. At the original size, Fourier transforming y and z and setting w momentum to zero gives cyclic x matrices with diagonal $4-2\cos(2πl/10+2πrx/5)$ and off-diagonal entries −1 for each neighbor. Direct diagonalization gave minima 0, 1.03355, 1.38197, 1.38197 and 1.03355 for r from 0 through 4. The neutral zero eigenvalue was simple. The bound concerns the spatial operator and can weaken if p grows. It does not prove a frequency gap for every nonlinear background.

## A time-dependent control

The exact homogeneous sequence with signs $+,+,-,-$ repeated and magnitude $e^{-245}$ has constant squared magnitude and solves the update. Its perturbations have stiffness $λ+49.8$. All lie in the linear stability interval because $0≤λ≤12$ and $4/τ^2=100$. Observing once per four ticks folds the zero-momentum frequency of 7.833982 down to 0.0200001. The residual frequency stays nonzero as momentum vanishes. The folded branch crosses zero at $λ=0.2$, away from zero momentum. A slow beat alone would be misleading. This one orbit does not exhaust time-dependent states.

Run `python3 run.py` to regenerate `results.json` using standard-library Python. Two runs gave identical files. This study assumes the reconstructed graph and its real recurrence. It adds no physical gauge field and gives no evidence that observed light follows this dynamics.

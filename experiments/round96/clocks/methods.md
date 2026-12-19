# Two clocks on the same trajectory

## Microscopic rule and applied field

Each site of a periodic cubic lattice carries five real amplitudes $u_k$ indexed modulo five. Coordinates $X,Y,W$ are the integer indices $x,y,w$ times the physical spacing $h=0.2$. Positive unit motion in $Y$ adds $x$ to the residue $k$, with the inverse step undoing that shift. The other unit steps and all five-step bonds preserve the residue. Write $L$ for the sum of neighboring field differences with weight $\kappa=0.20890894205034952$ on each unit step and one on each five-step bond along all axes. With $\Delta t=0.2$ the rule is

$$
 u_{n+1}=2u_n-u_{n-1}+\Delta t^2[Lu_n+F(u_n)+J\rho],
 \qquad F(u)=u[-1+0.1\log(u^2)].
$$

The full solver floors the argument of the logarithm at $10^{-100}$. Its initial alternating state is $(-1)^{x+y+w}U_n$ with $U_{-1}=U_0=84.79318771573914$, $U_1\simeq35.21$, $U_2=-U_1$, $U_3=-U_0$ and $U_{n+4}=-U_n$. The source is a unit-integral Gaussian centered at $(b,0,24)$ with standard deviation 1.6, cut at radius 8. Subtract the reciprocal box volume to compensate the uniform mode. A half-cosine ramp raises the drive over 1,000 ticks followed by 160 ticks of constant drive before launch. Larger-volume controls use a 1,200-tick ramp. The source remains on. The default size is $500^3$ visible sites or 625 million real amplitudes per time slice.

Before launch, the source affects all five residues identically, allowing evolution in a reflection octant. At launch overlay both packet harmonics on the same two prepared slices. The primary runs then evolve every nonlinear real amplitude together. The initial source history is recomputed for each drive sign and for the zero-strength reference. This is an externally imposed response experiment.

## Launch and velocity matching

Define the angular coefficient

$$
 Z_r=\frac25\sum_{k=0}^4 u_k e^{-2\pi i rk/5},\qquad r=1,2.
$$

For each harmonic use the top eigenvector $a_r$ of the period-five matrix with diagonal $4+2\cos(2\pi r x/5)$ and unit links to adjacent cell sites, normalized by $a_r(0)=1$. With corresponding top eigenvalue $z_r$ and longitudinal carrier increment $q_r$ per site, the positive spatial eigenvalue of $-L$ is

$$
 \lambda_r(q_r)=\kappa(8-z_r)+4\kappa\sin^2(q_r/2)+4\sin^2(5q_r/2).
$$

The ordered product of four temporal transfer matrices, each with upper row $(2+\Delta t^2[F'(U_n)-\lambda_r],-1)$ and lower row $(1,0)$, has eigenvalues $e^{\pm4i\omega_r\Delta t}$. We launch the real part of the two fields

$$
 Z_r(0)\,e^{2\pi i rk/5}=\epsilon_0 a_r(x)
 \exp[-(X^2+Y^2+W^2)/(2s^2)]\exp[i q_r w+2\pi i rk/5].
$$

The previous slice uses the same carrier and the previous complex component of the forward temporal eigenvector, normalized to one at launch. Its envelope center is $-\Delta t h\,\partial_q\omega_r$. Equal translation speeds can arise from distinct roots of the group-velocity equation. The first and second letters of HL or LH specify the higher or lower root for $r=1$ and $r=2$.

For each measured harmonic the action density is $A_r=\mathrm{Im}(\bar Z_{r,n} Z_{r,n-1})/\Delta t$. Its sum would be exactly conserved in the tangent approximation. Nonlinear mixing can change it. Position is the first circular moment's argument, converted to physical units. All packets here stay in the principal longitudinal interval. To match packet speeds, start at the desired group-velocity roots, then refine $q_1,q_2$ on simultaneous zero-drive runs only. Use the slope of the analytic dispersion for the first update and a secant through measured speeds thereafter. Hold a component fixed if its error does not exceed 0.00025. Stop on joint convergence or after five vacuum trials. The drive trials reuse the final launch. All reported slopes use ordinary least squares over the 41 samples from time 0 to 64 unless otherwise specified.

## Relational phase and motion

Use a shared detector center $W_d=vt$ with the target velocity $v$. Put $d=W-W_d$ using the shortest periodic displacement and $k_r=q_r/h$. The broad detector reads

$$
 S_r=\sum_{x,y,w} a_r(x)\exp[-(X^2+Y^2+d^2)/(2s^2)]e^{-ik_r d}Z_r.
$$

There is no temporal reference oscillator inside this expression. It is spatially weighted and uses the input carrier wave number. The narrow detector restricts $Y=0$, $x=-2,\ldots,2$, with the cell weights and longitudinal Gaussian width 0.35. All spatial weights are fixed in advance. The additional single-site test removes these weights, including carrier demodulation.

Define $\theta_r=-\arg S_r$ and the beat $\Theta=2\theta_1-\theta_2=-\arg(S_1^2\bar S_2)$ modulo $2\pi$. Relabeling the five residues cyclically by a common amount multiplies $S_r$ by a phase proportional to $r$. The product cancels this phase. For a distributed readout one must use a common convention across sites. The single-site product also cancels a relabeling restricted to the sampled site. It can be constructed using both harmonics of the same real field. This is an operational definition of an internal phase. The construction does not establish a bound oscillator.

For each drive, compute $-\arg(S_r^J/S_r^0)$ directly against the matched reference. Form its mean and half-difference for $+J,-J$. Combine the means with coefficients 2 and −1 for the primary beat. Compute a vacuum slope $\nu_r$ from the unwrapped signal. A separate audit directly forms the complex product before taking relative arguments. The nonlinear run measures both the reference and changed fields. The zero-source theory described below never reads a driven field.

To distinguish local phase response from motion, let $\delta W$ be the mean of both harmonics' sign-even changes in action center from their vacuum paths. Retain the primary reference detector and also compute a displaced detector to first order,

$$
 \delta\theta_r^{\mathrm{track}}
 =\delta\theta_r^{\mathrm{fixed}}
 -\mathrm{Im}\!\left[\frac{\partial_{W_d} S_r^0}{S_r^0}\right]\delta W.
$$

The derivative multiplies the integrand by $d/s^2+ik_r$ with the appropriate longitudinal width. A separate audit repeats this linearized displacement using the measured derivatives and displacements of each driven sign before averaging. This compares two first-order methods. Neither calculation reruns the full detector at a finite shift. The transverse aperture remains fixed. The single-site test uses only the nominal path.

## Metric and ray comparisons

A static lapse $g_{00}=-(1+2a\Phi^2)$ with flat spatial metric yields to first order along a fixed longitudinal speed

$$
 \frac{\delta(d\tau/dt)}{(d\tau/dt)_0}
 =\frac{a\Phi^2-v\delta v}{1-v^2}.
$$

For an ideal clock with vacuum rate $\nu_r$ measured on this path, this predicts $\delta\theta_r=\nu_r(a I_r-v\delta W)/(1-v^2)$. The primary path sets $\delta W=0$. The point model gives both harmonics the same $I=\int \Phi^2dt$ at the moving center. The profile model computes $I_r$ from the measured vacuum action distribution, integrating $\sum A_r\Phi^2/\sum A_r$ by trapezoids. As a drift control the audit also weights each interval with the observed vacuum phase increment rather than assuming a constant vacuum slope.

The field template uses the R81 softened periodic approximation $\Phi=JP(R)$ for shortest distance $R$ from the source in a box of length $L_b$,

$$
 P(R)=\frac{1}{1+0.04\kappa}\left[
 \frac{\mathrm{erf}(R/(\sqrt2 s_0))}{4\pi R}
 -\frac{0.22578495944075763}{L_b}
 +\frac{R^2+3s_0^2}{6L_b^3}\right],\qquad s_0=1.6.
$$

The constant is the cubic periodic Ewald correction. The quadratic term is due to the compensating uniform density and Gaussian smoothing. The template omits higher anisotropy, lattice corrections and preparation transients. The nonlinear simulations and the zero-drive derivative calculation use the actual lattice and applied source. The prior force normalization $a_{85}=1.0412216334383894\times10^{-6}/0.009741264685117592$ is the first R85 measured transverse bend divided by its force template. The alternative fitted value uses only the first harmonic's broad fixed-path phase in the first configuration.

For the ray prediction use $\delta\omega_r=\beta_r\Phi^2$ at the launch momentum. The corresponding fixed-path phase is $\beta_r I_r$. The motion correction is $-k_r\delta W$. Here $\beta_r$ is obtained from a local temporal transfer calculation. The spatial checkerboard pairs $\lambda_r$ with $C-\lambda_r$ for $C=12(1+\kappa)$. At uniform ordinary bias $\Phi$ expand the alternating background as $\Phi g_n+(-1)^{x+y+w}(U_n+\Phi^2 c_n)$. With $D=25$, $g=2(1,\eta,\eta,1)/(1+\eta)$ and $\eta=1+F'(U_0)/D$, the alternating response $c=(d,e,-e,-d)$ satisfies

$$
 \begin{pmatrix}C-D-F'(U_0)&D\\D&C-3D-F'(U_1)\end{pmatrix}\binom d e
 =0.1\binom{g_0^2/U_0}{g_1^2/U_1}.
$$

The two sublattices' average $F'$ supplies the diagonal term and half their difference supplies the mixing. Propagate the pair four ticks, reverse the checkerboard channel for half-period closure, then extract the frequency nearest the vacuum band. Evaluate $\beta=[\omega(0.02)-\omega(0)]/0.02^2$. The optional common multiplier for this prediction is the first harmonic's observed phase divided by its bare ray estimate in the calibration configuration.

For the independent ray estimate of the trajectory shift, integrate

$$
 \delta\dot k_W=-\beta\langle\partial_W \Phi^2\rangle_A,
 \qquad
 \delta\dot W=(\partial_{k_W}\beta)\langle\Phi^2\rangle_A
     +(\partial^2_{k_W}\omega)\delta k_W.
$$

Use centered physical wave-number differences with steps 0.005 and 0.001 for the two derivatives, respectively. Average both predicted displacements. The calibrated version multiplies the entire response by the same scalar as the fixed phase. These estimates omit profile distortion and propagation of scattered sidebands through the detector.

All prediction comparisons are deterministic. The primary error statistic is the sum of absolute prediction errors divided by the sum of absolute observed excesses. Near-canceling beats also require a separate sign check. The one calibration configuration is excluded from the primary aggregate for every model.

## Supplemental prediction from zero-source derivatives

The local ray estimate assumes a slowly varying background and a packet represented by one momentum. A separate calculation keeps the exact discrete propagation and detector response to second order in the applied drive and first order in the packet amplitudes. This supplemental calculation does not use the metric or ray templates. It was introduced after the first two nonlinear pairs. The [supplemental protocol](perturbation.md) designated all eight speed-0.56 settings as prospective.

Write the centered second time difference divided by $\Delta t^2$ as $\mathcal D$. Introduce a bookkeeping factor $\epsilon$ on the source, and expand the neutral field $B=B_0+\epsilon B_1+\epsilon^2 B_2+\cdots$. Here $B_0=(-1)^{x+y+w}U_n$. Start both coefficient histories at zero before the ramp. The coefficients include the actual source amplitude so the desired evaluation corresponds to $\epsilon=1$. Put $f_0=F'(B_0)$ and let $s_n$ denote the ramp. Evolve

$$
 (\mathcal D-L-f_0)B_1=J s_n\rho,\qquad
 (\mathcal D-L-f_0)B_2=0.1 B_1^2/B_0.
$$

The two coefficients in the local force derivative are $f_1=0.2 B_1/B_0$ and $f_2=0.2 B_2/B_0-0.1(B_1/B_0)^2$. The large alternating carrier stays away from zero. For each angular mode separately, let $L_r$ put phases $e^{\pm2\pi i r x/5}$ on the two unit $Y$ steps and define $K_r=\mathcal D-L_r-f_0$. Linearize in the packet amplitude and expand the complex wave through second order in the source. With the harmonic index suppressed,

$$
 K_r Z_0=0,\qquad K_r Z_1=f_1 Z_0,\qquad K_r Z_2=f_1 Z_1+f_2 Z_0 .
$$

The first equation uses the matched launch. The latter two start at zero on both launch slices because the perturbation is overlaid independently of the source. The solver evolves complex fields over the entire visible volume. No driven trajectory or fitted coefficient enters this calculation.

Project each order using the same linear spatial detector to get $S_0,S_1,S_2$. The even phase prediction is

$$
 -\mathrm{Im}\left[\frac{S_2}{S_0}-\frac12\left(\frac{S_1}{S_0}\right)^2\right].
$$

The subtraction is required because taking a phase is nonlinear. Apply the analogous positive-imaginary expression to the first circular moment of action and multiply by $L_b/(2\pi)$ for the longitudinal displacement. Construct order $j$ of the action as the sum of products of orders $a,b$ with $a+b=j$. The shifted phase prediction includes this independently predicted displacement multiplied by the derivative of the vacuum detector. The signed phase control uses $-\mathrm{Im}(S_1/S_0)$. Differences from the nonlinear data can include higher source orders, finite packet amplitude, nonlinear interaction between the two harmonics, and floating-point error.

The [single-site follow-up](site.md) samples $Z_1^2\bar Z_2$ directly at $x=y=0$ and $w$ nearest $vt/h$. In this last expression the subscripts again denote angular harmonics. The detector jumps between lattice points, so compare driven and vacuum signals at precisely the same points. We use no shifted readout for this test.

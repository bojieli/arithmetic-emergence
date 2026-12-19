# Testing the low-momentum limit

## Which wavelengths are long?

The five angular residues and transverse lattice remain fixed. The clock's longitudinal carrier momentum, its envelope bandwidth and the spatial variation of the applied field are three distinct scales. We reduce the carrier momentum by using only the lower branch and reducing the matched speed. We reduce the envelope bandwidth through wider localized launches and separately remove the envelope with a periodic extended wave. The latter test also sends the source wave number to zero. Neither experiment sends the microscopic spacing or the internal angular momentum gap to zero.

## Shared dynamics

There are five real values $u_k$ per visible site, with residue $k$ modulo five. The physical spacing and time step are $h=\Delta t=0.2$. A positive step in $y$ increments $k$ by the integer $x$ index, with the inverse shift on reversal. Other unit steps preserve $k$. A step of length five also preserves $k$. Write $L$ for the sum over neighbors of their values minus the site's value, with weight $\kappa=0.20890894205034952$ on each unit bond and one on each length-five bond, in all three axes. The update is

$$
 \mathcal D u=Lu+F(u)+J\rho,\qquad
 F(u)=u[-1+0.1\log(u^2)],\qquad
 \mathcal D u=(u_{n+1}-2u_n+u_{n-1})/\Delta t^2.
$$

The full numerical code floors the log argument at $10^{-100}$. The initial alternating state is $(-1)^{x+y+w}U_n$ with $U_{-1}=U_0=84.79318771573914$, $U_1\simeq35.21$, $U_2=-U_1$, $U_3=-U_0$, $U_{n+4}=-U_n$. The external source affects all residues equally and remains on during each observation. This arrangement studies response, leaving the source of a gravitational field unresolved.

The angular amplitudes are $Z_r=(2/5)\sum_k u_k e^{-2\pi i rk/5}$ for $r=1,2$. The transverse cell vector $a_r$ is the top eigenvector of a five-site cycle with diagonal $4+2\cos(2\pi r x/5)$ and unit neighbor entries, scaled to $a_r(0)=1$. For top eigenvalue $z_r$, the spatial eigenvalue at zero transverse Bloch momentum and longitudinal phase increment $q$ per site is

$$
 \lambda=\ell_r+4\kappa\sin^2(q/2)+4\sin^2(5q/2),\qquad
 \ell_r=\kappa(8-z_r).
$$

Use the four-step product of transfer matrices with upper row $(2+\Delta t^2[F'(U_n)-\lambda],-1)$ and lower row $(1,0)$. Its eigenvalues are $e^{\pm4i\omega\Delta t}$. The angles and eigenvector on the forward branch set the launch and the group velocity $h\,\partial_q\omega$.

## Why the long-wave ratio can remain different from one

The temporal operator of a weak clock on a slowly varying ordinary field $\Phi$ is shifted by the background dependence of $F'$. The spatial checkerboard reverses sign along every bond, pairing $\lambda$ with $C-\lambda$ for $C=12(1+\kappa)$. To second order write the nearly uniform background as $\Phi g_n+(-1)^{x+y+w}(U_n+\Phi^2 c_n)$. With $D=25$, $g=2(1,\eta,\eta,1)/(1+\eta)$, $\eta=1+F'(U_0)/D$, and $c=(d,e,-e,-d)$, the response satisfies

$$
 \begin{pmatrix} C-D-F'(U_0)&D\\ D&C-3D-F'(U_1)\end{pmatrix}
 \binom d e=0.1\binom{g_0^2/U_0}{g_1^2/U_1}.
$$

At each time add the mean of $F'$ on both parities to the pair's diagonal acceleration and half their difference as mixing. Propagate four ticks and reverse the alternating coordinate and its previous value for half-period closure. Follow the frequency branch continuous from $\Phi=0$. The mixing reverses under $\Phi\mapsto-\Phi$, a basis change that preserves isolated eigenfrequencies. The local coefficient $\beta$ is evaluated by $[\omega(0.02)-\omega(0)]/0.02^2$ using the R85 transfer algorithm.

An ideal lapse perturbation $g_{00}=-(1+2a\Phi^2)$ gives a moving clock a fractional shift $a\Phi^2/(1-v^2)$ along a fixed coordinate path. For a common time rescaling at rest we would therefore expect equal $\beta/\omega$. In contrast, a correction $\delta(\omega^2)=U\Phi^2$ gives $\beta=U/(2\omega)$ to this order. The ratio of fractional sensitivities is then approximately $(\omega_2/\omega_1)^2$. The two bare gaps remain distinct as $q\to0$. This supplies a second hypothesis about the two frequencies without identifying them with particle masses.

## Localized clock calculation

Use the full nonlinear field initialized with the real parts of $Z_r e^{2\pi i rk/5}$ for both harmonics. On the first launch slice,

$$
 Z_r=0.075\,a_r(x)\exp[-(X^2+Y^2+W^2)/(2s^2)]e^{iq_r w},
$$

where capital coordinates are physical lengths. Shift the previous envelope by minus one group-velocity step and multiply the carrier by the previous component of its temporal eigenvector normalized to current value one. Before overlaying these two launch slices, evolve a half-cosine ramp and hold with a compensated unit-integral Gaussian source. The Gaussian has standard deviation $1.6d$ and cutoff $8d$, with the inverse box volume subtracted. Its center is $(9.6d,0,vT/2)$. The symmetric neutral background before launch can be calculated on a reflection octant. After launch every real site amplitude evolves independently under the given coupled rule.

The [protocol](protocol.md) specifies the three scales $d$, source strengths, boxes, holds, speed targets and controls. The action $A_r=\mathrm{Im}(\bar Z_{r,n}Z_{r,n-1})/\Delta t$ provides a periodic center through its first circular moment. We match measured speeds using only no-drive trajectories. Start at the lower group-speed root. Correct the initial wave number using the derivative of group velocity, followed when needed by a secant through measured vacuum speeds, up to five trials. Hold a component fixed within tolerance. Stationary clocks start directly at $q=0$.

The broad detector weights $Z_r$ by the translated launch envelope, the cell vector, and $e^{-iq_r(W-vt)/h}$, all using periodic distances. The narrow detector instead uses $Y=0$ and the five-site cell around $X=0$, with longitudinal Gaussian width 0.35. Let $S_r$ be this projection. The vacuum rate $\nu_r$ is a least-squares slope of the unwrapped negative argument. The measured excess phase is half the sum of $-\arg(S_r^J/S_r^0)$ and $-\arg(S_r^{-J}/S_r^0)$ at the specified time. Thus only the response even under source reversal enters. The opposite contrast is a control. Every period-eight observation is 1.6 time units apart.

The unit-strength potential template uses the R81 softened periodic approximation

$$
 P(R)=\frac{1}{1+0.04\kappa}\left[
 \frac{\mathrm{erf}(R/(\sqrt2 s_0))}{4\pi R}
 -\frac{0.22578495944075763}{L_b}+\frac{R^2+3s_0^2}{6L_b^3}\right].
$$

Here $s_0=1.6d$, $L_b$ is the box length and $R$ is the shortest periodic source distance. The constant comes from the cubic Ewald sum and the quadratic term from the compensating background. The template omits higher cubic anisotropy, lattice corrections, cutoff and ramp effects. The simulation uses the actual source throughout. The code computes $I_r=J^2\int(\sum A_r P^2)/(\sum A_r)dt$ by trapezoids using measured vacuum profiles. The inferred lapse coefficient is $a_r=(1-v^2)\delta\theta_r/(\nu_r I_r)$, and the dispersion estimate uses $\delta\theta_r=\beta_r I_r$. The unweighted ratio omits both $I_r$ factors.

For two positive inferred coefficients with ratio $R$, any common normalization has worst relative error at least $|R-1|/(R+1)$. Equality is attained by the harmonic mean. The same statistic compares the supplemental $2\omega_r\delta\theta_r/I_r$ coefficients. Here $\omega_r$ denotes the laboratory frequency of the vacuum band at the matched carrier wave number. This distinction from the observed moving rate $\nu_r$ is essential.

## Extended-wave calculation

Use a source that is constant in X and Y and proportional to $\cos(2\pi w/N)$ in W. The strength is $\pm0.04$ times the longitudinal eigenvalue at one longitudinal period, with a half-strength repeat at the largest size. This makes the ordinary bias roughly independent of wavelength in the weak-response regime. The source differs from the localized Gaussian. A half-cosine ramp lasts $2N$ ticks and the full-amplitude hold lasts $N/2$. At rest we observe $N/4$ ticks at $w=0$. The ordinary bias is estimated from the mean over eight forward ticks of the parity average. Its squared value is integrated by trapezoids. Both clocks see the same integral, which cancels in the ratio.

With no transverse envelope, the two neutral values $B_+(w),B_-(w)$ on the parity classes form a closed nonlinear system. Every bond toggles parity. For sign $s$, the transverse acceleration is $4(1+\kappa)(B_{-s}-B_s)$ and the longitudinal neighbors are $B_{-s}(w\pm1),B_{-s}(w\pm5)$ with the usual weights. Evolve this neutral field with the onsite force and source. For an infinitesimal angular perturbation write

$$
 Z_r(x,y,w)=a_r(x)[f_r(w)+(-1)^{x+y+w}g_r(w)] .
$$

This subspace is invariant under the linearized update. Put $u=[F'(B_+)+F'(B_-)]/2$ and $m=[F'(B_+)-F'(B_-)]/2$. If $L_W$ is the longitudinal difference operator, the equations are

$$
 \mathcal D f_r=L_W f_r+(u-\ell_r)f_r+m g_r,\qquad
 \mathcal D g_r=-L_W g_r+(u-C+\ell_r)g_r+m f_r .
$$

The sign reversal of the longitudinal operator on $g_r$ follows from pairing the two checkerboard sectors. Launch $f_r=e^{iqw}$ with its temporal eigenvector, $g_r=0$ on both slices, and read the parity-averaged carrier $f_r(0)$. We use the known vacuum frequency for the normalization and directly check the no-drive phase evolution. At $q=0$ these are standing clocks. The common nonzero $q=2\pi/N$ gives different small group speeds but is observed at one fixed location. It provides a long-wave consistency check as both approach zero.

The separate check_plane.py reconstructs the original real lattice on a periodic $10\times10\times32$ volume with all five residues and direct bond indexing. It compares the central difference of nonlinear solutions under opposite probe amplitudes with the reduced first variation after eight ticks. This checks both parity components, both harmonics and both launch momenta at a small size. It cannot certify every large run or replace a proof of convergence.

## Exploratory interaction tests

The sign-odd phase discovered in the first smaller boxes motivated [a separate control](interference.md). At the middle scale and speeds 0 and 0.125, hold the matched wave numbers fixed. Multiply both initial modes by 0.2 or −1. Project each new sign-odd trace onto the original one by a zero-intercept least-squares fit. This isolates dependence on overall packet amplitude. The original even-response predictions are unchanged.

An independent weak-packet solver estimates the response from the Taylor coefficients of the neutral field and each angular mode at zero drive. Write $B=B_0+\epsilon B_1+\epsilon^2 B_2$ where $B_0$ is the alternating background. With $K=\mathcal D-L-F'(B_0)$, evolve $KB_1=J\rho$ including the specified ramp and $KB_2=0.1 B_1^2/B_0$ from zero perturbation histories. For each mode substitute its angular difference operator into $K$ to obtain $K_r$, then propagate

$$
 K_r Z_0=0,\quad K_r Z_1=f_1 Z_0,\quad K_r Z_2=f_1 Z_1+f_2 Z_0,
 \qquad f_1=0.2B_1/B_0,\quad f_2=0.2B_2/B_0-0.1(B_1/B_0)^2.
$$

Here subscripts indicate source orders. Only $Z_0$ has a nonzero launch. For projected signals $S_0,S_1,S_2$, first- and second-order changes in negative phase are $-\mathrm{Im}(S_1/S_0)$ and $-\mathrm{Im}[S_2/S_0-(S_1/S_0)^2/2]$. The derivative calculation treats the two angular modes separately and neglects their mutual nonlinear interaction. It uses the same sampled vacuum field integrals when reporting the inferred coefficient ratio.

For the analytic cross-check, matrix.py computes the isolated-band derivatives directly in the four-time-sample basis rather than differencing finite-bias transfer angles. It solves the antiperiodic partner's linear equation driven by the first-order mixing. Projection on the unperturbed periodic eigenvector gives the second-order shift including the second-order diagonal term. The coefficient check, measured-phase reanalysis by direct complex products and response ranges appear in audit.json.

# Model and matched measurements

This experiment asks how a clock moves through an externally maintained field. The unforced moving packet in R77 supplied the initial conditions. R81 adds a controlled source to the same spatial and temporal rule.

## Spatial graph and update

At each point of a periodic cubic lattice there are five real field values indexed by $k$ modulo five. One step in $Y$ adds $x$ to $k$, with $x$ an integer lattice index. The reverse step subtracts it. One step along $X$ or $W$ preserves $k$. Five steps in any direction return $k$ to itself. Write $L$ for the weighted sum of neighboring values minus the central value for each bond. The six single steps each have weight $\kappa=0.20890894205034952$, and the six five-step bonds weight one. The update with $h=\Delta t=0.2$ is

$$
 u_{n+1}=2u_n-u_{n-1}+\Delta t^2[Lu_n+F(u_n)+J\rho],\qquad
 F(u)=u(-1+0.1\log u^2).
$$

The numerical code floors the log argument at $10^{-100}$. The carrier without a source is $(-1)^{x+y+w}U_n$ with $U_0=U_{-1}=84.79318771573914$, $U_1\simeq35.21$, $U_2=-U_1$, $U_3=-U_0$, $U_{n+4}=-U_n$. Its overall sign is a control. The even number of grid sites and the source's even integer displacement preserve this parity convention.

The source density is a Gaussian with standard deviation 1.6, truncated at radius 8 and normalized on the grid with volume element $h^3$. Subtract the reciprocal box volume so the sum vanishes. This compensates the marginal constant mode. The neutral, source-only field is independent of $k$, so reflection through the source center reduces this calculation to one octant without a change of equations. A half cosine raises the source from zero to its specified value. Following the hold time, add the packet to both time slices, keep the drive constant and evolve the full 625 million real values per slice. The initial phase depends on the total ramp and hold measured in ticks. The octant calculation continues separately for a source-only reference.

## Clock and trajectories

A transverse cell vector $a_x$ of period five is the positive top eigenvector of the matrix with diagonal $4+2\cos(2\pi r x/5)$ and unit links to neighbors. Set $a_0=1$. For top eigenvalue $z$, the packet band has

$$
 \lambda=\kappa(8-z)+4\kappa\sin^2(q/2)+4\sin^2(5q/2).
$$

To propagate a linear perturbation for one step, the upper row of its two-slice transfer matrix is $(2+\Delta t^2[F'(U_n)-\lambda],-1)$ with lower row $(1,0)$. The four-step product has eigenvalues $e^{\pm i4\Delta t\omega}$. Use its forward oscillatory eigenvector, normalized to current coordinate one, to obtain the previous complex amplitude. The packet at launch is the real part of

$$
 \epsilon a_x\exp[-(X^2+Y^2+W^2)/(2s^2)]\exp[i(q w+2\pi r k/5)].
$$

Here $X,Y,W$ use physical units, $w=W/h$, $s=9.5$, $q=0.16$ in forward trials. The previous slice shifts the envelope center to $-v\Delta t$, using $v=h\,\partial_q\omega$. This is an approximate packet launch. A paired no-drive trajectory removes much of its intrinsic spreading and velocity bias.

We track two independent weights. First compute a diagnostic energy density with kinetic term from centered velocity, potential $V=u^2(1.1-0.1\log u^2)/2$, and one quarter of each incident weighted bond difference squared. Subtract the same expression on fields and velocities averaged over the five copies, replicated five times. Linear drive terms cancel. The code uses centered velocity and bond differences and a log-ratio expansion of the potential difference to reduce cancellation. This is an instantaneous energy diagnostic. Exchange with the background and time discretization both affect it.

The second weight uses $Z=(2/5)\sum_k u_k e^{-2\pi i r k/5}$ and $A=\mathrm{Im}(\bar Z_n Z_{n-1})/\Delta t$. This sum over space is exactly conserved for the tangent field in exact arithmetic by Hermiticity of the spatial operator and reality of the time-varying diagonal. The full nonlinear dynamics can transfer action between harmonics. Each center is the angular coordinate of the first circular moment of its weight. Unwrap $W$ about nominal propagation. The larger control has period 120 and stays inside its principal interval, so the default period-100 correction leaves it unchanged.

For clock phase project $Z$ onto $a_x$ over $x=-2,\ldots,2$ at $Y=0$. Interpolate over four longitudinal sites at the vacuum center or at the probe's own longitudinal center, keeping the transverse aperture fixed. Report the change of negative unwrapped argument in radians. The term “moving” thus refers to longitudinal tracking. We do not infer a proper time from these numbers. All fits use equally spaced ordinary least squares. For any displacement $D$ relative to its matched reference, the reported bend is the slope over $48\le t\le64$ minus that over $0\le t\le16$.

For signed strengths $\sigma |J|$ and offsets $\tau b$ with $\sigma,\tau\in\{-1,1\}$, the transverse signed and even effects are means of $\sigma\tau D$ and $\tau D$, respectively. For phase and longitudinal velocity omit the $\tau$ factor. The source-only eight-tick forward average and its centered transverse derivative are interpolated separately along the no-drive action path. The action and energy changes in these calculations use deterministic finite contrasts. Numerical residuals are empirical and give no statistical confidence interval.

## Exploratory controls and dispersion estimate

The tangent solver evolves the complex $r$ mode on the independently evolving source-only real field $B$ with $F'(B)=-0.8+0.2\log|B|$ and angular factors $e^{\pm2\pi i r x/5}$ on the two unit $Y$ bonds. It excludes packet feedback exactly at first order in packet amplitude. A separate spatial projection demodulates the carrier wave across the whole box, weighted by the translated launch Gaussian and $a_x$. Another test demodulates only $2n+1$ nearby longitudinal samples centered at the nearest nominal site and averages them with binomial weights $\binom{2n}{n+j}/4^n$. This mild averaging suppresses a component alternating at each site. The largest such aperture uses 13 sites. This calculation uses direct complex ratios relative to vacuum without accumulating phase.

For a slowly varying, locally uniform ordinary bias $\Phi$, approximate the background as

$$
 B_n=\Phi g_n+(-1)^{x+y+w}(U_n+\Phi^2 c_n).
$$

For $A=U_0$, $B=U_1$, $D=\Delta t^{-2}$, the normalized neutral linear solution is $g=(1,\eta,\eta,1)2/(1+\eta)$ with $\eta=1+F'(A)/D$. With $C=12(1+\kappa)$, the second-order checkerboard response $c=(d,e,-e,-d)$ solves

$$
 \begin{pmatrix} C-F'(A)-D&D\\ D&C-F'(B)-3D\end{pmatrix}
 \binom d e=0.1\binom{g_0^2/A}{g_1^2/B}.
$$

All bonds flip checkerboard sign, pairing $\lambda$ with $C-\lambda$. The mean of $F'$ over the two sublattices enters both diagonal elements of this pair, and half their difference gives the mixing. Reversing $\Phi$ reverses only the mixing, equivalent to sign reversal of one basis vector. This rules out a linear frequency shift on an isolated branch in the uniform approximation. Propagate four steps and reverse the checkerboard channel for half-period closure. Extract the eigenangle continuous from the vacuum branch. The quadratic shift coefficient $\beta=[\omega(0.02)-\omega(0)]/0.02^2$ is checked at 0.01, 0.04 and 0.08. This is a model for a slowly varying bias, with no claim of exact spatial uniformity in the experiment.

Use the approximate mean-zero periodic field per unit strength

$$
 P(R)=\frac{1}{1+0.04\kappa}\left[
 \frac{\mathrm{erf}(R/(\sqrt2\,s_0))}{4\pi R}
 +\frac{C_0}{L}+\frac{R^2+3s_0^2}{6L^3}\right],
 \qquad s_0=1.6.
$$

The cubic cell's constant term $C_0$ comes from splitting the compensated periodic point-source Green function into real-space complementary-error and reciprocal-space Gaussian sums, subtracting the singular term at the origin. The quadratic term solves the compensating uniform density, with $3s_0^2$ added by Gaussian convolution. Higher cubic anisotropy and ramp transients are omitted. The code checks two split parameters independently.

At $R=\sqrt{b^2+(vt-24)^2}$, the ray estimate uses $\delta\omega=\beta J^2 I(R)$ and $\ddot X=D_x\beta J^2 (b/R)\partial_R I$ for $D_i=\partial^2\omega/\partial k_i^2$ in physical wave numbers. We compare $I=P^2$ with its average under a spherical density proportional to $\exp(-r^2/s^2)$. The latter equals

$$
 I(R)=\int_0^\infty \frac{rP(r)^2}{\sqrt{\pi}s R}
 [e^{-(r-R)^2/s^2}-e^{-(r+R)^2/s^2}]\,dr .
$$

Use either constant $s$ or $s(t)^2=s(0)^2+t^2(2D_x^2+D_w^2)/(3s(0)^2)$, an isotropic approximation to spreading. Integrate the acceleration twice by trapezoids, then apply the data's same slope contrast. This exploratory calculation uses the vacuum dispersion and no adjusted normalization. It omits ray distortion, details of Floquet sidebands and the circular-moment estimator's nonlinear sensitivity to shape. Its phase integral describes local frequency accumulation and omits changes in path or projection.

# Methods for the matched-speed test

## Direct question

Consider two oscillatory wave packets traveling along the same path at the same measured speed. If the external field perturbs one common static metric, their pointlike limits should have the same transverse coordinate acceleration. Extended probes can sample different fields, so the test estimates that difference explicitly. We compare a specific static metric and averaging prescription with a model in which each packet's dispersion relation determines its coupling.

## Lattice, field and launch

The graph is a periodic cubic array of $M^3$ visible sites, with $M=500$ by default. Physical coordinates $(X,Y,W)$ equal integer site indices $(x,y,w)$ times $h=0.2$. Each site has five real components indexed by $k$ modulo five. A positive unit step in $y$ adds $x$ to $k$. Its inverse subtracts $x$. Unit steps in $x,w$ and steps of length five in any direction preserve $k$. With $L$ the weighted sum of all neighboring differences, the six unit bonds have weight $\kappa=0.20890894205034952$ and the six length-five bonds have weight one. The rule is

$$
 u_{n+1}=2u_n-u_{n-1}+\Delta t^2[Lu_n+F(u_n)+J\rho],\qquad
 F(u)=u(-1+0.1\log u^2),\qquad \Delta t=0.2.
$$

The log argument is numerically floored at $10^{-100}$. The unforced alternating state $(-1)^{x+y+w}U_n$ has $U_0=U_{-1}=84.79318771573914$, $U_1\simeq35.21$, $U_2=-U_1$, $U_3=-U_0$, $U_{n+4}=-U_n$. The source is a unit-integral Gaussian of standard deviation 1.6 centered at $(b,0,24)$, truncated at radius 8, with the reciprocal box volume subtracted. This compensates the marginal uniform mode. The source strength follows a half-cosine ramp for 1,000 ticks, then stays fixed for 160 ticks before launch and throughout the encounter. The background field is identical in all five components. Reflection through its source center reduces the background calculation to an octant.

A packet with angular harmonic $r$ is represented by the complex coefficient $Z=(2/5)\sum_k u_k e^{-2\pi i r k/5}$. In the tangent calculation, the field $B$ is the independently driven background. Evolve $Z$ by the first variation of the update, with $F'(B)=-0.8+0.2\log|B|$ and complex factors $e^{\pm2\pi i r x/5}$ on the two unit $y$ bonds. The tangent field excludes packet feedback. The full nonlinear controls evolve all real components with the packet added at launch.

Let $a$ be the positive top eigenvector of the five-site cell matrix with diagonal $4+2\cos(2\pi r x/5)$ and unit links to neighbors, with $a_0=1$ and eigenvalue $z$. A Bloch wave of longitudinal phase increment $q$ at zero transverse momentum has spatial eigenvalue

$$
 \lambda=\kappa(8-z)+4\kappa\sin^2(q/2)+4\sin^2(5q/2).
$$

The four-step product of the two-slice matrices with first row $(2+\Delta t^2[F'(U_n)-\lambda],-1)$ and second row $(1,0)$ has eigenvalues $e^{\pm4i\omega\Delta t}$. The launch is

$$
 Z_0=0.15\,a_x\exp[-(X^2+Y^2+W^2)/(2s^2)]e^{iqw}.
$$

The previous slice uses the same carrier, an envelope centered at $-v_g\Delta t$, and the previous amplitude of the forward eigenvector normalized to one at tick zero. Here $v_g=h\,\partial_q\omega$. In nonlinear controls use $\Re[Z_ne^{2\pi i r k/5}]$ on the two launch slices.

The dispersion curve has a maximum group speed. Its two sides can support the same speed at different wavelengths. The lower and higher branches refer to the numerical value of $q$. Neither label describes a different harmonic. For each target speed solve $v_g(q)=v$ on the selected branch by bisection. Because finite packets spread, refine $q$ using only the fitted speed of no-drive runs. The first correction uses the derivative of $v_g$, followed by a secant through the two most recent vacuum measurements. Stop within 0.0002 or after five attempts. The actual measurements and every preceding attempt are in results.json. The same final launch is used for the signed pair. This speed choice uses no deflection data.

## Trajectories and frozen models

Define the local action $A=\mathrm{Im}(\bar Z_n Z_{n-1})/\Delta t$. Its spatial sum is conserved by the tangent evolution in exact arithmetic. It can vary in the nonlinear dynamics. Position is the argument of the first circular moment weighted by $A$, converted to physical units. Unwrap $W$ near the nominal center. The larger control stays inside the principal interval, so the default period-100 correction has no effect. Each coordinate is sampled every eight ticks through time 64. The forward speed uses ordinary least squares on all 41 samples. In addition, the nonlinear controls measure the center from energy relative to the field averaged across the five components, using centered velocity, quarter-weighted squared incident bond differences, and potential $u^2(1.1-0.1\log u^2)/2$. This diagnostic energy is not an exact discrete invariant.

Write $\mathcal B$ for slope over $48\le t\le64$ minus slope over $0\le t\le16$. With source at positive $b$, define outward bend $B=-\mathcal B[(X_++X_-)/2-X_0]$. The signed control uses $(X_+-X_-)/2$ instead. Auxiliary phase differences equal minus the argument of the driven-to-vacuum ratio of complex projections onto the translated launch envelope and cell, with the nominal carrier removed. We report the even terminal difference, slope and largest absolute signed component. These phase measurements do not enter the velocity predictions.

For $g_{00}=-(1+2a\Phi^2)$ and flat spatial metric in the specified coordinates, the leading transverse acceleration along an unperturbed straight path is $-a\,\partial_X(\Phi^2)$. Terms introduced by parametrizing the geodesic by coordinate time are parallel to the initial velocity. This experiment takes the effective potential to be proportional to the squared applied field because earlier data at fixed wave number found the deflection even under source reversal.

Approximate $\Phi$ by $JP(R)$, with $R$ the shortest periodic distance from the source and $L_b=Mh$ the box length. The R81 compensated periodic Green function approximation is

$$
 P(R)=\frac{1}{1+0.04\kappa}\left[\frac{\mathrm{erf}(R/(\sqrt2 s_0))}{4\pi R}
 -\frac{0.22578495944075763}{L_b}+\frac{R^2+3s_0^2}{6L_b^3}\right],\qquad s_0=1.6.
$$

The constant comes from an Ewald sum for a unit periodic cube. The quadratic term solves the compensating uniform density and includes Gaussian smoothing. Higher cubic anisotropy, the source cutoff, lattice corrections and finite-ramp transients are absent in this template. The simulated field uses the actual driven lattice throughout.

Compute $G_n=\sum A_n\partial_X(P^2)/\sum A_n$ on the entire measured vacuum field. The template is $T=100\mathcal B[\int\!\int G\,dt^2]$ using two trapezoidal integrations at the observation cadence. A separate diagnostic $T_c$ multiplies the weight by $\cos(2\pi X/L_b)$ in both numerator and denominator. This approximates the derivative of the circular center under small local displacements. Neither weighting models complicated deformations. The sums use the actual finite-packet profile at every recorded time, with no Gaussian shape assumption after launch.

The dispersion alternative uses Hamilton's ray equations $\dot k_X=-\partial_X\omega$ and $\dot X=\partial_{k_X}\omega$ with a leading local shift $\delta\omega=\beta\Phi^2$. For a carrier launched at zero transverse momentum, $D_x=\partial^2_{k_X}\omega$ gives $\ddot X\simeq-D_x\beta\,\partial_X(\Phi^2)$. This approximation omits changes of the local group velocity caused directly by spatial variation of $\beta$, higher derivatives across the packet momentum distribution and shape changes induced by the source.

Let $c$ denote the single calibration launch and $i$ a new launch. The three frozen predictions are

$$
 B_i^{\mathrm{metric}}=B_c\frac{T_i}{T_c^{\mathrm{cal}}},\quad
 B_i^{\mathrm{dispersion}}=B_i^{\mathrm{metric}}\frac{\beta_i D_{x,i}}{\beta_c D_{x,c}},\quad
 B_i^{\mathrm{absolute}}=T_i\beta_i D_{x,i}.
$$

Here $T_c^{\mathrm{cal}}$ means the same template evaluated at the calibration launch. The cosine-weighted variant replaces both template values. Report absolute relative errors $|B_i^{\mathrm{predicted}}/B_i-1|$ on every held-out trial. Calibration itself is excluded. No stochastic sample model is assumed.

## Independent perturbation calculation

The frozen coefficient calculation in polar.py propagates a four-step matrix at a small uniform bias and at zero bias. The auxiliary matrix.py derives the same quantity by perturbing a four-component temporal eigenvector analytically. This gives an independent check on the numerical derivatives and suggests a simplified model.

Set $A_0=U_0$, $A_1=U_1$, $D=\Delta t^{-2}$ and $C=12(1+\kappa)$. At locally uniform weak bias the checkerboard background has expansion $\Phi g_n+(-1)^{x+y+w}(U_n+\Phi^2 c_n)$, with $g=2(1,\eta,\eta,1)/(1+\eta)$ and $\eta=1+F'(A_0)/D$. The correction $c=(d,e,-e,-d)$ solves

$$
 \begin{pmatrix}C-F'(A_0)-D&D\\D&C-F'(A_1)-3D\end{pmatrix}\binom d e
 =0.1\binom{g_0^2/A_0}{g_1^2/A_1}.
$$

All bonds flip checkerboard sign, so the partner eigenvalue is $C-\lambda$. The first-order off-diagonal derivative of $F'$ is $b_n=0.2g_n/U_n$ and its second-order diagonal coefficient is $d_n=0.2c_n/U_n-0.1(g_n/U_n)^2$. The sign of the off-diagonal coupling can be reversed by a basis change. This suppresses a linear shift of an isolated band in the uniform approximation.

Write $K(\lambda,\omega)$ for the temporal operator

$$
 (Ku)_n=e^{-i\omega\Delta t}u_{n+1}+e^{i\omega\Delta t}u_{n-1}
 -[2+\Delta t^2(F'(U_n)-\lambda)]u_n.
$$

The carrier eigenvector $u$ is periodic in four samples and solves $Ku=0$. The partner uses $K_h=K(C-\lambda,\omega)$ with antiperiodic closure. Set $t=\Delta t^2K_h^{-1}(bu)$ and $N=\langle u,\partial_\omega K\,u\rangle$. For an isolated solution,

$$
 \beta=\Delta t^2\frac{\langle u,d u\rangle+\langle b u,t\rangle}{N},
 \qquad D_x=-\Delta t^2\frac{\Vert u\Vert^2}{N}(2-\kappa z'').
$$

Here $z''$ is the second derivative of the top cell eigenvalue under transverse link phases $e^{\pm ihk_X}$. The code computes it using the reduced inverse of $z-H$ on the complement of the cell eigenvector. The additive two in $D_x$ is the curvature of the length-five bond term in physical units.

Both coefficients contain the same frequency sensitivity. Their ratio cancels $N$ exactly. Variation in $\beta/D_x$ remains possible through the normalized temporal vector, cell curvature, and partner mixing. The supplemental model [specified separately](curvature.md) tests how well a constant ratio works when only vacuum curvature and one calibration are used. It predicts the calibrated metric expression multiplied by $(D_{x,i}/D_{x,c})^2$.

## Sensitivity to the calibration choice

This descriptive check was added after primary data had begun to arrive. For any positive template $F_i$ and positive bend $B_i$, write $c_i=B_i/F_i$. One shared scale $a$ would give errors $|a/c_i-1|$. All predictions can be within 20% precisely if

$$
 0.8\max_i c_i\le 1.2\min_i c_i .
$$

If $l=\min c_i$ and $u=\max c_i$, the maximum error for any $a$ is attained at an endpoint. Equating the endpoint errors gives the minimax coefficient $2lu/(l+u)$ and minimum achievable worst error $(u-l)/(u+l)$. The calculation uses $F_i=T_i$ for the metric, $T_i\beta_iD_{x,i}$ for dispersion and $T_iD_{x,i}^2$ for the supplemental curvature model. It also rotates the calibration across each of the observed cases. This tests sensitivity to the chosen anchor after seeing the outcomes. It cannot replace the prospective score.

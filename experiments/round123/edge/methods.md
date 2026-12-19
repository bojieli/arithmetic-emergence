# How identical launch energies can give opposite bends

## The field equation

The experiment uses a periodic cube with $m=360,480,600$ visible sites along each direction. Five real field values at each site carry angular labels modulo five. Let $X,Y,W=0.2(x,y,w)$ be the physical coordinates. A unit step in $y$ increases the angular label by the integer $x$ modulo five. Its reverse undoes the increment. Unit steps in $x,w$ and steps of five sites on any axis leave that label unchanged. Define $L$ as the sum of center minus neighbor over these bonds with unit-step weight $\kappa=0.20890894205034952$ and length-five weight one. The step size is $\tau=0.2$.

With $P$ the local angular mean replicated at all five labels, set $Q=1-P$, $C=12(1+\kappa)$, $D=1-L/C$, $S=DPu$ and $\psi=Qu$. We evolve

$$
 \delta_\tau^2u=-Lu+u[-1+0.1\log(\max(u^2,10^{-100}))]+J\rho
 +\gamma\{DP(\psi L\psi)+Q[S L\psi+L(S\psi)]\}.
$$

The interaction comes from the specified potential $-\gamma\sum S\psi L\psi$. We simulate $\gamma=0.001$ and $\gamma=0$ separately. All terms act on both waves and the ordinary field throughout each active run. The reference is a checkerboard $\sigma_i U_n$ with $\sigma_i=(-1)^{x+y+w}$ and eight samples $(a,b,-b,-a,-a,-b,b,a)$, $a=84.79318771573914$, $b\simeq35.21$. The logarithmic slope on this background has period four. The new potential leaves the angular vacuum dispersion unchanged since $\psi=DPu=0$ there.

## Why the bending prediction changes sign

Every spatial bond has odd length and every visible period is even. Thus

$$
 \sigma L\sigma = C-L.
$$

This identity is independent of the angular shifts because $\sigma$ is constant in the angular coordinate. It pairs the entire lower packet spectrum with an upper spectrum, including all its finite-width components. It is the parity of the spatial graph that supplies the pairing. The arithmetic in the angular coordinate supplies the distinct wave labels but does not require this choice of graph or potential.

For angular index $r=1,2$, the spatial eigenvalue at the bottom of the band is $\lambda_r=\kappa(8-\zeta_r)$ where $\zeta_r$ is the top eigenvalue of the five-site cycle with unit neighbor entries and diagonal $4+2\cos(2\pi r x/5)$. A physical transverse momentum $p$ multiplies the unit bonds in $x$ by $e^{\pm0.2ip}$ and adds $4\sin^2(p/2)$ to the eigenvalue. At $p=0$ the band minimum has zero slope and positive curvature. Its partner $C-\lambda_r(p)$ has the opposite curvature.

Let $F$ be the onsite acceleration. Write $\Omega(\lambda)$ for the single-mode frequency obtained from the four-step transfer matrices with first row $(2+\tau^2[F'(U_n)-\lambda],-1)$ and second row $(1,0)$. Choose the forward phase $e^{-4i\tau\Omega}$ in $0<4\tau\Omega<\pi$. In this spectral interval the half-trace decreases with $\lambda$ so $\Omega'(\lambda)>0$. The two edges have opposite frequency curvature because $\lambda'_r(0)=0$. For the chosen branches the transverse curvatures are approximately $2.158,1.871$ for the lower pair and $-0.291,-0.291$ for the upper pair.

The uniform weak-field derivative $\chi=\partial_\phi\Omega$ is negative at both edges. It follows from varying the transfer matrices with the ordinary zero mode $G_n$ of mean one. The added interaction varies the first entry by $2\tau^2\gamma G_n\lambda$. On these isolated branches the original checkerboard perturbation has no diagonal first-order frequency shift. The normalized sensitivities $-\chi/(\gamma\Omega)$ are approximately 1.00073 and 1.00097 for the lower pair and 1.06980 and 1.06424 for the upper pair.

With a slowly varying field the ray equations for each band read

$$
 \dot p_X=-\chi\,\partial_X\phi,\qquad
 \dot X=\partial_{p_X}\Omega,\qquad
 \ddot X\simeq -D_X\chi\,\partial_X\phi,\quad D_X=\partial_{p_X}^2\Omega.
$$

Both rays gain local wave number toward a positive field. Their velocities respond with opposite signs because their curvatures differ. This is a conditional ray prediction. The full nonlinear trajectory test checks whether it survives finite width, finite time, interference between the waves and a self-generated ordinary field.

## Energy matching

Use $Z_r=(2/5)\sum_k u_k e^{-2\pi i r k/5}$. The lower wave starts from a Gaussian of width $s=9.6d$, with $d=m/480$, times the normalized five-site cell eigenvector and peak amplitude 0.075. The previous slice is multiplied by the previous temporal eigenvector component for the lower edge. Each upper wave instead receives the eigenvector at $C-\lambda_r$ and the checkerboard multiplier on both slices. No longitudinal phase gradient is imposed.

The complete packet is a superposition of many spatial eigenvectors. In each, the angular solution at linear order is $c_+p_n+c_-\bar p_n$ where $p_0=1$, $p_{n+4}=e^{-4i\tau\Omega}p_n$. From the two slices compute the positive linear energy

$$
 E=\sum_\lambda\Omega(\lambda)
 \frac{\mathrm{Im}(p_{-1})}{\tau}\left(|c_+|^2+|c_-|^2\right).
$$

The sum includes every transverse band and both temporal signs in the retained Fourier window. The full real energy convention adds a common $5/2$. In every matched launch the upper wave is multiplied by $\sqrt{E_{\mathrm{lower}}/E_{\mathrm{upper}}}$ before any driven calculation. A lower wave retains its original amplitude. We compare each harmonic to its own low reference. In a mixed launch the two different harmonics need not have equal energies. The sum for a given size is held fixed over the band substitutions. These are linear Floquet energies on one specified branch. The complete nonlinear evolution need not conserve them.

The [spectral method](../../round108/localized/energy.md) uses Fourier modes in $y,w$ and five-site Bloch cells in $x$. The upper problem reuses the lower eigenvectors before modulation and substitutes $C-\lambda$ in every scalar recurrence. We retain offsets within twelve of the central mode and compare a radius of nine. A separate three-dimensional tangent run checks net action and the time-weighted spatial density, including interference between both signs of temporal frequency. Reference energies and all amplitude multipliers are in schedule.json (`schedule.json`).

## Field, detectors and predictions

The box side is $96d$. The ordinary source has a Gaussian profile of width $1.6d$ centered at $(9.6d,0,0)$, cutoff at five widths, discrete integral one and a compensating uniform subtraction of the inverse volume. Its strength rises with a half cosine for $960d$ ticks and holds for $160d$ ticks before launch. It remains at zero or $\pm8d$ for the full $256d$-tick observation. The external field $\phi$ is the half difference of two independent source-only ordinary histories, averaged over eight ticks. Each geometry is rerun with and without the extra potential. The mirror, half-strength and equal-amplitude controls are separate variations of the smallest upper pair.

The broad detector projects onto the unshifted launch cell and Gaussian at the origin. The thin detector uses five central $x$ sites at $y=0$ and a Gaussian of width 0.35 in $W$. Both include the upper checkerboard factor when appropriate. The excess phase is minus the argument of the driven signal divided by the paired no-drive signal. Sampling every eight ticks aliases the absolute high frequency. The known transfer branch supplies one turn per readout to the reported upper vacuum rate. The driven-to-vacuum phase ratio cancels that common winding. The sign experiment requires a sufficiently small excess and a nonvanishing projection, as specified in the [protocol](protocol.md).

For each harmonic define the local action $a_i=\mathrm{Im}(\bar Z_{i,n}Z_{i,n-1})/\tau$. The packet center is the argument of the circular moment $\sum_i a_i e^{2\pi i X_i/L_b}$ multiplied by $L_b/(2\pi)$ where $L_b$ is the box side. Compute the slope in the last quarter minus the slope in the first quarter by least squares. The reported bend is half the difference under drive reversal. Apply this contrast at positive coupling, then subtract its zero-coupling counterpart as a control. The ray phase integrates $\chi\sum a_i\phi_i/\sum a_i$ on the no-drive packet. For a circular coordinate, the gradient weighting uses $a_i\cos(2\pi X_i/L_b)$ with its own normalization. Multiply the weighted centered gradient by $-D_X\chi$, integrate twice by trapezoids and apply the same slope difference. The calibration uses no driven response.

## Momentum convention and independent checks

The translation derivative $B=(T_X^5-T_X^{-5})/(10h)$ with $h=0.2$ is skew-adjoint and commutes with the angular spatial operator. A wave near the lower edge has the expected sign of residual momentum under $B$. Since $\sigma B\sigma=-B$, a wave near the opposite edge has the reversed sign. We report the raw momentum and the momentum **relative to the chosen carrier**, obtained with $B$ or $-B$ as appropriate. There is no need to choose this convention to measure the sign of real-space bending.

Following the [earlier derivation](../../round108/localized/methods.md), propagate the first-order angular vacuum $z$ and the additional derivative $y$ due to the new coupling. The source-only field now uses a single-tick derivative. For $H_i=\mathrm{Re}(\bar z_i(Lz)_i)$ and net action $A=\sum_i a_i$, the relative phase of the two-slice overlap obeys $\delta\theta=-\gamma\tau\sum S_iH_i/A$ summed over sites and preceding ticks with $S=D\phi$. The raw translation impulse obeys $\delta p=\gamma\tau\sum_n\mathrm{Re}\langle[B,S_n]z_n,Lz_n\rangle$. Both identities apply to either band. Independently compare these predictions to the whole-volume measurements of the signed coupling contrast on full nonlinear triplets. The aggregate compares the action-weighted phase sum and the oriented impulse against the unforced nonlinear spatial source applied to $S$ and $BS$. The latter uses a smooth-field approximation to the commutator. None of these global diagnostics replaces the local-detector and real-space tests.

## A conditional obstruction to a common acceleration

Suppose a weak local scalar field changes the dispersion in each isolated band smoothly as $\Omega_j(p)+\chi_j(p)\phi(X)+O(\phi^2)$ with positive laboratory frequencies selected in advance. Assume the perturbation preserves reflection symmetry at a resting extremum, and use the ray equations with common physical $X,t$. If $\chi_j(0)<0$ for each clock and the curvatures $D_j$ include both signs, then for nonzero field gradient the leading accelerations $-D_j\chi_j(0)\partial_X\phi$ necessarily include both signs. No change in the **magnitude** of a scalar coupling alone can restore universal attraction and retain a common sign of the rest-clock shifts. A momentum convention reversing both the measured momentum sign and its conversion to velocity leaves this physical conclusion unchanged.

The statement is conditional. It assumes the upper and lower excitations count as equally legitimate probes of a single metric. A theory restricted to a lower band, a theory with different probe dynamics, or a detector coupled to only a subset of excitations requires separate tests. The sign comparison also depends on choosing positive frequencies on the same Floquet branch. A different branch changes the quasienergy statement. The real-space displacement comparison uses the fields directly.

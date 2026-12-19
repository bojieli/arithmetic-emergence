# Predicting the finite-packet response without evolving the nonlinear equation

The [real-space equation and Floquet quadratic](../../round247/resonance/theorem.md) use the ordinary field only. On the two-dimensional grid the symbol is $L_j(k)=4-2\cos(jk_x)-2\cos(jk_y)$. Every field on this grid is represented in the measurement. The nonlinear solver uses double precision and a two-dimensional FFT for the initialization and energy detector. Between these times each tick acts directly on the real-space field.

## Initial modes

For each of the two packet centers, sample a square of discrete Fourier offsets extending at least five spectral widths in each direction. Let $A_i$ and $B_k$ be the complex coefficients at launch, including the envelope translation and the carrier phases in [the design](design.md). Their real-space series include their complex conjugates. For a nonzero spectral mode with four-step phase $\theta_i$, let $X_{i,r}$ denote its free values at the four ticks $r=0,1,2,3$, with $X_{i,0}=1$ and $X_{i,-1}=\zeta_i$ the preceding-slice eigenvector. The fields are localized by superposition. No rigid envelope translation is assumed after launch.

## Four-step defect of the free energy

The signed detector isolates the cubic term with two factors from the first packet and one from the second. Its Fourier terms must have total momentum zero modulo the periodic grid. For these supports the mixed-sign choices do not close, leaving only the all-positive spatial packet indices and their conjugates. Here positive means the unreflected packet label. The second spatial center is negative in both coordinates. Sum over ordered pairs $i,j$ in packet A such that $k=-i-j$ belongs to B. For each term write

$$
V=-\frac{\gamma}{2}T_iT_jT_k(D_i+D_j+D_k),\quad
\alpha=\theta_i+\theta_j+\theta_k,\quad
S=\sum_{r=0}^3 X_{i,r}X_{j,r}X_{k,r}.
$$

The [three-wave calculation](../../round247/resonance/theorem.md) gives the free energy defect coefficient $C=i_{\mathrm{imag}}\, n^2\alpha V S/4$, where $i_{\mathrm{imag}}=\sqrt{-1}$. Set $z=\exp(-i_{\mathrm{imag}}\alpha)$. The contribution after P periods is

$$
2\operatorname{Re}\left[A_i A_j B_k C\sum_{v=0}^{P-1}z^v\right].
$$

This accounts for dispersion, finite overlap, temporal modulation and detuning by direct triad summation. The implementation uses symmetry to combine distinct ordered pairs.

## Defect of the corrected energy

Use the [four-step Hamiltonian expansion](../../round231/shadow/derivation.md) to compute the cubic interaction corrections. Define the midpoint position and momentum coefficients $u_i=(1+\zeta_i)/(2a)$, $p_i=a(1-\zeta_i)/h$, where $a,b,b,a$ is the periodic homogeneous solution with unit mean. Let $U=u_i u_j u_k$ and $Y=u_i p_j p_k+p_i u_j p_k+p_i p_j u_k$. Set

$$
c=a^{-2},\quad d=(ab)^{-1},\quad l=b^{-2},\quad A=c+2d+l,\quad s=c/2,\quad t=s+d,
$$

$$
g_{aa}=A/3-(2d+l)/2,\quad g_{bb}=A/3-l/2,\quad g_{ab}=2A/3-(2d+l),
$$

$$
h_a=A^2/6-s(A-s),\qquad h_b=A^2/6-t(A-t).
$$

At cubic order only the product of one free and one nonlinear gradient survives the gradient correction. Differentiating the cubic potential twice along p gives the Hessian correction. Together they yield

$$
J_0=V n^2 (a^3+b^3) U/2,
$$

$$
J=J_0+\frac{h^2 V}{4}\left[
2 n^2(h_a a^3+h_b b^3)Y+
n^4\{2g_{aa}a^5+2g_{bb}b^5+g_{ab}(a^2b^3+a^3b^2)\}
(L_i+L_j+L_k)U\right].
$$

The original centered energy uses $C+(z-1)J_0$ and the corrected energy uses $C+(z-1)J$ instead of C in the finite sum. A finite regular correction cannot alter the exactly phase-matched coefficient because then $z=1$. At finite width the nearby frequencies have $z\ne1$, so the response ratio is quantitative information. The six-launch comparison uses the same predictions on smooth backgrounds, intentionally omitting their effect on free propagation and on the effective vertices.

The predictor includes no actual nonlinear fields or fitted detector values. Its truncation is in field amplitude around the zero solution. The GPU evolution retains the full saturation, sixth-power potential and all generated spatial modes.

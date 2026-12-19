# Can local clock traces determine total energy?

Three clocks with total energies in the ratio **1 to 2 to 10** can give identical complex histories, phase slopes and winding throughout a finite observation region. They can even have the same total momentum and charge. The ambiguity persists at infinite measurement precision. A known spatial profile supplies essential information for extrapolating to total energy.

## Exact counterexample in one winding sector

Use the continuum logarithmic rotor with speed one, circle length 12, $k=2\pi r/12$ and $a=0.1$. Write $x$ for the axial coordinate and $\rho^2=y^2+z^2$. The field

$$
\phi=e^{-a\rho^2/2+iks}u(x,t)
$$

obeys $\phi_{tt}=\Delta\phi+\phi_{ss}-(1-a\log|\phi|^2)\phi$ with the base Laplacian if

$$
u_{tt}=u_{xx}-(1+2a+k^2-a\log|u|^2)u .
$$

Set the logarithmic force to zero at zero. The energy per unit internal length after integrating the transverse coordinates is

$$
E=\frac{\pi}{2a}\int_{\mathbb R}
\left[|u_t|^2+|u_x|^2+(1+3a+k^2-a\log|u|^2)|u|^2\right]dx .
$$

Take $\gamma=(1-v^2)^{-1/2}$, $\omega^2=1+3a+k^2$. A boosted steady Gaussian crossing the detector at zero is

$$
u_G=\exp[-a\gamma^2(x-vt)^2/2+i\omega\gamma(t-vx)],
\qquad E_G=\gamma(\pi/a)^{3/2}(\omega^2+a/2).
$$

At time zero leave the entire field unchanged and add to its axial reduced **time derivative** the term

$$
\delta u_t=b\,e^{-i\omega\gamma vx} f((|x|-L)/d),\qquad
f(y)=\max(1-y^2,0)^4,
$$

where b is real and $L>d>0$. This modifies two disjoint intervals. It preserves the initial density everywhere and the full internal harmonic. Since the perturbation is in phase with the field, the charge change vanishes pointwise. Its kinetic cross term integrates to zero because the real part of the unperturbed velocity in that phase is odd in x. So does its contribution to axial momentum. Transverse momentum changes vanish on integrating the odd transverse gradients, and internal momentum is unchanged. Direct integration gives

$$
E-E_G=\frac{\pi}{a}b^2d\int_{-1}^{1}(1-y^2)^8dy
=\frac{\pi}{a}b^2d\frac{65536}{109395}.
$$

This additional energy has no finite upper bound as b varies.

## Why no local detector can tell

On $|x|\le R$, $|t|\le T$ the two solutions agree whenever $R+T<L-d$. The one-dimensional wave integral formula samples initial data only on $[x-|t|,x+|t|]$ and the force inside that cone. The Gaussian is nonzero on every compact cone. Near its values the force is locally Lipschitz, so uniqueness there follows by applying the integral inequality for differences and continuing until the cone is covered. The same argument works backward in time. All spatial derivatives and all detector traces agree in the open region. A moving detector can use any R enclosing its trajectory and aperture over the observation interval.

The logarithm at zero does not introduce a propagation channel. For completeness, on bounded sets the force has modulus of continuity at small separation $s$ bounded by $C s(1+|\log s|)$. If either argument has magnitude below $2s$, estimate both values directly. Otherwise the connecting segment stays at least s from zero and a derivative bound suffices. The reciprocal of this modulus has divergent integral at zero, giving uniqueness by separation of the integrated difference inequality. Existence for these one-dimensional data on finite intervals follows by smoothing the logarithm to $\log(|u|^2+\epsilon)$ and passing to a limit in the wave integral formula. The force is uniformly bounded by $C(1+|u|)\log(2+|u|)$. On each finite time interval the cone formula bounds the running supremum by an initial constant plus a constant times the integral of this growth function of the supremum. Its reciprocal also has divergent integral at infinity. This yields a uniform bound, and the integral formula with bounded force gives equicontinuity on compact sets. Outside the enlarged perturbation intervals the limit equals the Gaussian by cone uniqueness.

The construction changes the axial velocity profile within a **single** harmonic. It adds no new winding sector. The result concerns global energy of the field. It leaves intact inference restricted to an isolated exact Gaussian or the energy of a specified observable region.

## Finite radius when the Gaussian assumption is justified

On the crossing slice the full Gaussian energy density per internal length is

$$
e_G=e^{-a(\gamma^2x^2+\rho^2)}
\left[\gamma^2\omega^2-a+a^2\gamma^4x^2+a^2\rho^2\right].
$$

For a cylinder $|x|\le X,\rho\le R$, put $U=\sqrt a\gamma X$, $V=aR^2$, $P=\operatorname{erf}(U)$ and $B=1-e^{-V}$. Integrating the density, the missed fraction is

$$
D(X,R)=1-PB+
\frac{a[\gamma^2 U e^{-U^2}B/\sqrt\pi+V e^{-V}P]}
{\gamma^2(\omega^2+a/2)}.
$$

A ball of radius R lies between concentric cylinders, so the missed fraction is between $D(R,R)$ and $D(R/\sqrt2,R/\sqrt2)$. The script also integrates the spherical tail directly by starting the transverse integral at $\sqrt{R^2-x^2}$ for $|x|\le R$. For $v=0.6,r=2$, the ball misses 4.887% at radius 6, 0.3251% at 8 and 0.00964% at 10. More generally a known bound $|e|\le M e_G$ outside the ball gives an absolute truncation error at most $M E_G D(R/\sqrt2,R/\sqrt2)$. The observations alone supply no such M.

## Reproduction and positive control

Run `python3 run.py` with the Python standard library. We use $L=7,d=1,R=1,T=2$, $v=0.6,r=2$ and $b=0,5.349149638,16.047448914$ with the unrounded values determined by the exact energy formula. Simpson integration over $[-32,32]$ gives relative energies 1, 2 and 10 to within $10^{-12}$. Any common estimate for the first and third has worst-case relative error at least $9/11$, obtained by balancing the two endpoint errors. This is a lower bound for any deterministic estimator using only the shared observations.

An explicit centered wave scheme compares the baseline and doubled-energy case on $[-18,18]$ with zero exterior values, steps $1/16,1/32,1/64$ and time step half the spatial step. On every grid the trace differences throughout $|x|\le1$ through time 2 are exactly zero by the discrete stencil. Maximum center errors relative to the analytic Gaussian decrease from 0.000594 to 0.0000371. The continuum signal cannot arrive at $x=1$ before time 5. At 4.5 the computed difference falls from $2.84\times10^{-8}$ to zero with refinement. At time 6 the three values are 0.12293, 0.12618 and 0.12691. The later signal confirms that the extra energy is dynamically coupled. The exact domain-of-dependence argument concerns the continuum wave equation. A continuous-time spatial lattice or global spectral truncation need not have a strictly sharp cone.

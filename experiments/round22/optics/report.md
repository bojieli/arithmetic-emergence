# Does equality of gravitational mass and energy select the optics?

For a particular family of static scalar theories we can answer this exactly. Equality holds for the whole family. Matching the first two bending coefficients simultaneously is impossible within it. This does not rule out other scalar theories, additional fields or dynamical metric theories.

## An independent route to the identity

Use a scalar u with canonical gradient energy $F=\int |\nabla u|^2 d^3x/(2\kappa)$ and an isotropic static metric with clock factor N and length factor A. At fixed charge the rotating matter energy is the sum of a time contribution $T=Q^2/(2\int A^3 f^2/N)$, a gradient contribution $D=\int NA|\nabla f|^2/2$ and a potential contribution $V=\int NA^3 U(f)/2$. Assume localized stationary solutions in three noncompact spatial dimensions and asymptotically flat boundary conditions. Scaling both profiles in radius at fixed charge yields

$$-3T+D+3V+F=0.$$

Consider the field variation $\delta u=1+cu$. Require that it change $\log N$ by −1 and $\log A$ by a constant γ pointwise. These are sufficient assumptions chosen for this construction. Integration gives $N=(1+cu)^{-1/c}$ and $A=(1+cu)^{γ/c}$, with the exponential limit for c zero and $1+cu>0$. In the variables of the companion mass study, $g=-\log N$ and $du/dg=e^{cg}$. This variation changes the total energy by

$$-(T+D+V)+γ(-3T+D+3V)+2cF=-(T+D+V)+(2c-γ)F.$$

The variation approaches one at infinity. On a stationary solution only the outer flux survives. For $u\sim \kappa M/(4πr)$ this is $-M$. Hence choosing $c=(γ-1)/2$ enforces $M=T+D+V+F$ for any such solution. We assume a weak, static exterior and ignore exponentially small matter tails. The argument does not establish moving-body equivalence or the stability of the interior.

## Prediction independent of the source profile

Set $m=\kappa M/(4π b)$ with impact parameter b. Outside the source $u=mx$ for $x=b/r$. The optical index is $n=A/N$. For an incoming ray use $x(0)=0$, $x'(0)=1$ and

$$x''+x=\tfrac12\partial_x n(mx)^2.$$

The outgoing zero minus π gives the bending angle. Expanding the index squared as $1+2(1+γ)u+B u^2$ gives $B=(1+γ)[2(1+γ)-c]$. The first perturbation of x is $(1+γ)(1-\cos φ)m$. The second solves the forced oscillator with forcing $Bm^2\sin φ$. Consequently the angle is $2(1+γ)m+π Bm^2/2+O(m^3)$. Matching the Schwarzschild linear coefficient forces γ to one, which implies B equals eight. Schwarzschild has $n^2=(1+u/2)^6/(1-u/2)^2$, giving B of 7.5. The difference survives mass calibration by distant slow orbits.

## Numerical test and a misleading calibration

We integrate the full ray equation by fourth-order Runge–Kutta, locate the outgoing zero by bisection and compare 1,024 and 2,048 steps per π. Symmetric differences at ±0.001 and ±0.0005 with extrapolation check the first two coefficients. Negative m is a numerical derivative control. The fine-grid coefficients agree with the analytic values to within 0.000002.

Fitting γ at m of 0.001 gives 0.99960679. Keeping that value fixed gives excess bending of 0.184 percent at m of 0.01 and 0.646 percent at 0.03. Fitting at 0.03 instead gives γ of 0.98772981 and underpredicts the 0.001 result by 0.595 percent. These are comparisons to a known metric in vacuum, with no observational data. For direct physical use both trajectories must stay outside the source.

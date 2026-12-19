# When does a charged packet lose its shape?

At coupling $g^2=0.05$, two widely separated half-charge packets have lower energy by 2.50 units, yet small quadrupole distortions of the single packet still cost energy. At $g^2=0.1$ an arbitrarily small quadrupole distortion can lower energy. A purely radial calculation misses this instability.

These are results for the electrostatic model of round 35. There is a dynamical Maxwell field, a logarithmic complex scalar and no external magnetic flux. The harmonic index one sets $C=1+(\pi/6)^2$. We keep $\alpha=0.1$ and total charge $Q=\sqrt{C+3\alpha}(\pi/\alpha)^{3/2}=220.92693$ fixed. The conclusions concern this branch of numerical stationary solutions.

## An explicit energy-lowering deformation

Let $f$ and $q$ be the radial scalar amplitude and charge density. At an instant with zero amplitude velocity and no spatial current, the energy subject to Gauss's law is
$$
E=\tfrac12\int \big[|\nabla f|^2+(C+\alpha-2\alpha\log f)f^2+q^2/f^2\big]\,d^3x
+\frac{g^2}{8\pi}\iint\frac{q(x)q(y)}{|x-y|}\,d^3x\,d^3y.
$$
The Coulomb term includes the entire exterior electric field. Denote it by $U_E$ and the gradient energy by $K$.

Move every point with the volume-preserving matrix $S_t=\operatorname{diag}(e^t,e^t,e^{-2t})$. Transport both densities by composition with $S_t^{-1}$ and solve Gauss's law for the new charge distribution. The charge and all local integrals without derivatives are unchanged. The infinitesimal displacement changes the amplitude in the quadrupole sector. Angular averaging the gradient and pair separation gives exactly
$$
\Delta E=K\left(\frac{2e^{-2t}+e^{4t}}3-1\right)
+U_E\left[e^{-t}\int_0^1\frac{du}{\sqrt{1+(e^{-6t}-1)u^2}}-1\right]
=\left(4K-\frac45U_E\right)t^2+O(t^3).
$$
Thus $U_E>5K$ is sufficient for a negative shape direction even before optimizing charge redistribution. At $g^2=0.1$, $K\simeq3.048$ and $U_E\simeq19.170$, giving a coefficient near −3.145. Both signs of strain at magnitude 0.001 lower energy in the exact expression. This analytic criterion is conditional on the profile energies. Their values here are numerical. The sufficient criterion crosses near 0.07901.

## Optimizing the perturbation

For any fixed amplitude, minimizing over charge density with total charge fixed gives $q=f^2v$, $v=\omega-\Phi$ with electrostatic potential $\Phi$. The stationary background solves
$$
-\Delta f+(C-2\alpha\log f-v^2)f=0,\qquad \Delta v=g^2f^2v.
$$
The fields are regular at the center, $f$ decays, and the outer flux of $v$ is $g^2Q$. Write $D_l=-s^{-2}\partial_s(s^2\partial_s)+l(l+1)/s^2$ at radius $s$. For amplitude perturbation $\eta Y_{lm}$, the change in covariant phase rate satisfies
$$
M_l\delta v=-2g^2fv\eta,\qquad M_l=D_l+g^2f^2.
$$
The radial perturbation preserves the total flux. Higher multipoles match to a decaying $s^{-l-1}$ exterior. Differentiating the scalar equation gives the reduced fixed-charge Hessian
$$
H_l=L_l+4g^2 fv M_l^{-1}fv,\qquad L_l=D_l+C-2\alpha\log f-2\alpha-v^2 .
$$
Freezing the electric potential would omit a positive term. The reported eigenvalues use the amplitude norm $\int s^2\eta^2ds$.

The solver counts negative eigenvalues of the symmetric block matrix with diagonal blocks $L_l-\lambda$ and $-M_l$ and off-diagonal $2g fv$. Subtracting the dimension of $M_l$ by Schur elimination gives the number of Hessian eigenvalues below $\lambda$. Radial finite volumes include shell weights. Bisection finds the lowest eigenvalue for each of five sectors.

At $g^2=0.1$ the radial eigenvalue is +0.03881. The translation mode tends to zero. The quadrupole and octupole values are −0.03455 and −0.01473, and degree four gives +0.03416. The quadrupole crosses near 0.06361 and the octupole near 0.09079. The equal-split energy gap crosses near 0.03086, where the quadrupole still has curvature +0.07100. The tests leave open other ways of losing stability.

## What negative curvature implies for time evolution

For this model a linear argument connects negative shape curvature to growth under regular finite mode truncations. Write $a$ for the perturbation of spatial phase gradient plus vector potential, and $b$ for the perturbation of covariant phase rate. The quadratic Lagrangian in a nonradial sector contains
$$
\tfrac12\|\dot\eta\|^2-\tfrac12\langle\eta,L_l\eta\rangle
+\int\left[\tfrac12 f^2 b^2+2fv\eta b-\tfrac12 f^2 |a|^2
+\frac{|\nabla b-\dot a|^2-|\nabla\times a|^2}{2g^2}\right]d^3x.
$$
Eliminate the auxiliary $b$ by stationarity. The static amplitude block becomes $H_l$. The vector kinetic matrix $T$ is nonnegative since its quadratic form minimizes the sum of $f^2 b^2$ and $|\nabla b-\dot a|^2/g^2$. The vector stiffness $J$ from the mass and curl terms is positive on regular finite bases inside a positive background. The remaining mixed term has form $\langle\eta,B\dot a\rangle$. For real growth rate $p>0$ eliminate $a$ to obtain
$$
[H_l+p^2 I+p^2 B(J+p^2 T)^{-1}B^T]\eta=0.
$$
In a compatible finite truncation, a negative lowest eigenvalue at zero must cross zero by $p=\sqrt{-\lambda_{\min}(H_l)}$ since the extra term is nonnegative. This gives an upper bound of about 0.186 for the quadrupole crossing at the reported curvature. This argument assumes consistent boundary and gauge treatment and positive vector stiffness. We computed the static Hessian only. The actual growth rate, convergence of the dynamical spectrum on infinite space and eventual nonlinear splitting remain unresolved.

## Reproduction and numerical sensitivity

Run `python3 run.py` using the standard library. The script includes the round 35 stationary solver. It writes `results.json` with energies, Gauss and virial diagnostics, finite strains and mode tests. Repeated runs produced identical files.

At box radius 32, decreasing spacing from 0.2 to 0.025 shifts the quadrupole crossing from 0.063604 to 0.063612. The absolute translation residual decreases from $2.81\times10^{-6}$ to $4.37\times10^{-8}$. Increasing radius to 40 at spacing 0.05 changes the quadrupole eigenvalue at 0.1 by less than $10^{-9}$. Root brackets in the file concern each discrete grid. They exclude neither continuum discretization errors nor other branches of solutions.

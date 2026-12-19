# A localized Gaussian with a finite escape threshold

For the specified complex logarithmic Klein–Gordon model, the frequency-two particle has a stable local energy minimum at fixed charge, modulo position and phase. A larger perturbation can escape to unbounded amplitude at the **same charge**. The barrier is sharp, including against changes of shape. The stability statement below applies while a finite-energy evolution with the stated conservation laws exists. It does not supply a global well-posedness theorem.

## Linearized spectrum in the rest frame

Take $\phi_{tt}-\Delta\phi+(1-\log|\phi|^2)\phi=0$ in three spatial dimensions with the force extended continuously at zero. The standing wave is $e^{i\omega t}f$, $f=\exp[(4-\omega^2-|x|^2)/2]$. Write the perturbation inside the rotation as $a+ib$. At first order,

$$
a_{tt}-2\omega b_t+(-\Delta+|x|^2-5)a=0,\quad
b_{tt}+2\omega a_t+(-\Delta+|x|^2-3)b=0 .
$$

The oscillator eigenvalues are $2n+3$ with multiplicity $(n+1)(n+2)/2$. This follows by tensoring the three one-dimensional Hermite bases. A temporal exponential has

$$
(\lambda^2+2n-2)(\lambda^2+2n)+4\omega^2\lambda^2=0 .
$$

At $n=0$ the nonzero squared exponent is $2-4\omega^2$, so the radial frequency at $\omega=2$ is $\sqrt{14}$. At $n=1$ the nonzero squared exponent is $-2-4\omega^2$. Both levels also have a double zero per spatial eigenfunction with one eigenvector, allowing secular phase and translation shifts. For $n\ge2$ the quadratic in $\lambda^2$ has positive coefficients and nonnegative discriminant, giving imaginary exponents. At $\omega=1/2$ the radial growth rate is one. At $\omega^2=1/2$ the radial root is degenerate.

This is the spectrum of the formal linearization in the oscillator basis. The derivative of the force becomes singular as the background tends to zero in the tails. An ordinary uniform Taylor estimate on an arbitrary small energy ball cannot be assumed.

## Nonlinear energy barrier for unrestricted shapes

Use $C=\pi^{3/2}$ and define, with $u=\phi$ and $p=\phi_t$,

$$
E=\tfrac12\int [|p|^2+|\nabla u|^2+(2-\log |u|^2)|u|^2],\quad
Q=\operatorname{Im}\int\bar u p,\qquad
P=-\operatorname{Re}\int\bar p u_{x_1}.
$$

All integrals are over $\mathbb R^3$. Assume $H^1\times L^2$ fields, finite absolute logarithmic integral, time-continuous norms and conserved $E,Q,P$, as follow by integration by parts for sufficiently regular decaying solutions.

For a boost $|v|<1$ along the first axis let $\gamma=(1-v^2)^{-1/2}$, $R^2=\gamma\|u\|_2^2/C$, $j=Q/C$. Then

$$
\frac{\gamma(E-vP)}C\ \ge\ U_j(R)=\frac{j^2}{2R^2}+\frac{R^2}{2}(5-2\log R).
$$

**Spatial estimate.** For $\|w\|_2^2=C R^2$,

$$
\int(|\nabla w|^2-|w|^2\log |w|^2)\ge C R^2(3-2\log R).
$$

Indeed write $w=R e^{-|x|^2/2}f$, $d\mu=C^{-1}e^{-|x|^2}dx$. Integration by parts reduces this to $\int |f|^2\log |f|^2d\mu\le\int |\nabla f|^2d\mu$ with unit squared norm. This is the sharp Gaussian logarithmic Sobolev inequality for variance $1/2$. Apply it first to compactly supported data and pass by truncation. Equality in the Euclidean estimate requires a translated Gaussian with constant phase by the real equality characterization and the modulus gradient inequality. See [Carlen, Superadditivity of Fisher’s information and logarithmic Sobolev inequalities](https://www.sciencedirect.com/science/article/pii/002212369190155X).

**Boosted estimate.** In $2(E-vP-\alpha Q)$ complete the squares

$$
|p+vu_{x_1}-i\alpha u|^2+\gamma^{-2}|u_{x_1}+i\alpha\gamma^2 vu|^2+
|\nabla_\perp u|^2+(2-\log |u|^2-\gamma^2\alpha^2)|u|^2 .
$$

Remove the spatial phase by taking $w(X,x_\perp)=e^{i\alpha\gamma^2 v x_1}u(x)$, $X=\gamma x_1$. Apply the spatial estimate, then optimize the lower bound at $\alpha=j/(\gamma R^2)$. This proves the claim. Equality at $R=1,j=2$ gives exactly the frequency-two boosted Gaussian and its velocity data, up to translations and phase.

At rest, also projecting $p$ onto the real direction $u$ improves the lower bound by $\dot R^2/2$. For $j=2$, $U_2$ has a minimum of 4.5 at one and a local maximum of 27.33573 at $R_b=7.38409$. These are the two roots of $R^4(4-2\log R)=4$. A continuous trajectory starting inside the barrier with energy below its top cannot cross $R_b$. At large $R$, $U_2\to-\infty$. There is no global energy minimum at fixed charge.

## Conditional orbital stability

For clarity take a sequence of initial states with $R\to1$, $j\to2$ and $\gamma(E-vP)/C\to4.5$ for fixed v. Convergence to the orbit in $H^1\times L^2$ together with convergence of the logarithmic integral suffices. At all times of regular evolution, $R$ remains uniformly near one by the strict local minimum and continuity. Both nonnegative deficits in the completed-square proof tend uniformly to zero.

Here is why vanishing spatial deficit forces shape convergence. After normalization to fixed squared norm $M=C$, let $w_n$ be any sequence approaching the spatial minimum $I(M)=M[3-\log(M/C)]$.

1. Applying the spatial bound to $s^{3/2}w_n(sx)$ with fixed $0<s<1$ bounds the gradients, since the logarithmic integral changes by $3M\log s$. The sequence cannot vanish locally. Otherwise the unit-cube interpolation estimate $\int|w_n|^{10/3}\le c\sup_B\|w_n\|_{L^2(B)}^{4/3}\|w_n\|_{H^1}^2$ over a unit-cube tiling would drive the integral to zero. Jensen applied with density $|w_n|^2/M$ would send the logarithmic integral to minus infinity.
2. Translate to obtain a nonzero weak limit with squared norm $m$ and strong local $L^2$ convergence. Split by smooth inner and outer cutoffs with squared sum one, transitioning across a shell of width one and bounded derivatives. The sum of the split spatial functionals exceeds the original by at most a constant times the shell mass, from the gradient product rule and binary entropy bounded by $\log 2$. First pass along the sequence, then send the shell radius to infinity. This gives $I(M)\ge I(m)+I(M-m)$, impossible for $0<m<M$ by strict subadditivity. Hence the convergence is strong in $L^2$.
3. The positive part of the logarithmic integral converges by interpolation with the bounded $L^6$ norm. Fatou for its negative part and weak lower semicontinuity for gradients force the limit to attain equality and the gradient norms to converge. Thus convergence is strong in $H^1$ up to translation and phase.

Undoing the boost and using the first completed square controls $p$ in $L^2$. Applying this argument to any alleged sequence of bad times proves uniform orbital closeness in $H^1\times L^2$ on the respective existence intervals. It does not imply convergence to a single prescribed worldline. Control of energy or logarithmic tails in the initial hypothesis matters because very dilute distant fields can carry significant logarithmic energy.

## Exact escape channel and checks

Set $u=z(t)e^{-|x|^2/2}$. Direct substitution gives $z''+(4-2\log|z|)z=0$. With $z(0)=1$, $z'(0)=b+2i$, the charge is fixed at $j=2$ and the radial energy is exactly $\dot R^2/2+U_2(R)=4.5+b^2/2$. The threshold for positive kicks is

$$
b_*=\sqrt{2[U_2(R_b)-4.5]}=6.75807 .
$$

At threshold the solution approaches the unstable radius asymptotically. Above it the radius increases without bound. Escape takes infinite time since the time integral at infinity behaves as $\int dR/(R\sqrt{2\log R})$. This is a nonlinear runaway without finite-time blowup in the Gaussian sector.

Run `python3 run.py` to regenerate `results.json`. The code integrates the complex amplitude directly by fourth-order Runge–Kutta at 400, 800 and 1600 steps per unit time. It compares with the independently reduced radial potential, checks oscillator polynomials through level twelve and evaluates energy bounds for off-profile widths.

| Kick | Finest observed radius | Diagnostic |
|---|---|---|
| 0 | 1 within $2\times10^{-14}$ | steady rotation |
| 0.01 | 0.99733 to 1.00268 | period 1.679255 versus linear 1.679252 |
| 0.5 | 0.87660 to 1.14465 | period 1.68668 |
| $0.99b_*$ | 0.27422 to 6.69796 | bounded through time 20 |
| $1.01b_*$ | reaches 20 | first crossing at 4.630891 |

The last crossing shifted by less than $3\times10^{-7}$ between the final two resolutions. The largest finest-grid absolute errors in normalized energy and charge were below $2\times10^{-11}$ and $10^{-12}$. Separate launch shapes $u=s^{-3/2}e^{-|x|^2/(2s^2)}$, $p=2iu$ have excess energy $3(s^{-2}-1+2\log s)/4$ in units of C. At $s=1.25$ the admissible norm ratio stays between 0.909 and 1.102 by the all-field bound. This is an analytic enclosure, not a nonlinear PDE simulation.

The complex field, its phase charge, the Lorentzian kinetic term and the logarithmic potential are inputs. A localized moving solution does not establish quantization, a vacuum particle dispersion law, spontaneous formation or universal gravitational coupling.

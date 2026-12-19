# Can a local bond make fields propagate in a shared geometry?

**An intensity-dependent bond can change the propagation coefficient of small disturbances.** For a uniform background the same coefficient works across all tested directions and wavelengths after accounting for lattice dispersion. It does not move the exact front of the explicit update. The effective metric suggested by the kinetic terms also fails a fixed-mass clock test. This leaves a field-dependent wave equation and no demonstrated gravitational law.

## Changing one part of the rule

Use 4,500 vertices $(x,y,z,w)$ with periods $(10,10,5,9)$. The three forward moves increase $x$ by one, increase $y$ by one while adding $x$ to $z$, or increase $w$ by one. Include inverse moves. The middle operation repeated $b$ times adds $bx$ modulo five. Our extra coupling has no derivation from that multiplication rule.

For one real variable per vertex put
$$
E=\tfrac12\sum_i\dot u_i^2+\sum_i V(u_i)+\sum_{\{i,j\}}U(u_i,u_j),\qquad
V(a)=\tfrac12a^2(1.1-0.1\log a^2),
$$
$$
U(a,b)=\tfrac12 K(a,b)(a-b)^2,\qquad
K=1+\tfrac{\lambda}{2}(a^2+b^2).
$$
Use the continuous limit for $V(0)$. Count each bond once. The quartic correction is symmetric, even under a global sign flip and zero at equal endpoints. We chose $\lambda=0.2$ to keep every bond stiffness positive. Other potentials are possible. The original logarithmic site potential is unbounded below at very large amplitude, so energy conservation alone gives no global stability guarantee.

The force is the negative gradient of potential energy. A bond contributes $-Kd-\lambda a d^2/2$ at its first endpoint, where $d=a-b$. The second term is the force from changing the bond stiffness itself. At $\lambda=0$, the explicit rule $u'=2u-u_{\mathrm{prev}}+h^2 F(u)$ with $h=0.2$ recovers the [original test](../../round38/gravity/run.py).

## How a disturbance actually propagates

For a perturbation $v$ about a moving background $u$, differentiating the full force gives
$$
(DF\,v)_i=\sum_{j\sim i}W_{ij}(v_j-v_i)-M_i v_i,\quad
W_{ij}=K(u_i,u_j)+\lambda (u_i-u_j)^2,
$$
$$
M_i=0.8-0.1\log u_i^2+\lambda\sum_{j\sim i}
\left[2u_i(u_i-u_j)-\tfrac12(u_i-u_j)^2\right].
$$
The derivative is singular at a zero of the background. No sampled background in the tangent run was zero. Freezing $K$ would omit both the additional edge term and the induced site term.

Start with $u_i=u_{{\mathrm{prev}},i}=0.5+1.5\exp(-d_i^2/6)$, where $d_i$ is distance from the origin in edges. Perturb only the current value at the origin. By step 14, the graph diameter, the exact tangent differed from a centered nonlinear difference at perturbation $10^{-5}$ by $4.31\times10^{-10}$ or less in relative Euclidean norm. The frozen approximation differed by 40.8%.

At the first possible arrival step $d_i$, the response is $h^{2d_i}$ times the sum over shortest paths of the product of successive $W$ values evaluated when each edge is traversed. This follows by induction because remaining at a vertex costs an extra step. All $W$ are positive. Direct evolution gave zero outside the graph ball and agreed with the path products to relative error below $10^{-12}$. In the last shell the first signal was about 3.606 times the original signal. It arrived on the same step. The first responses there are extremely small, so an instrument with a detection threshold could register a different arrival.

## How much geometry does that imply?

On a homogeneous snapshot $u=A$ the linearized acceleration on a graph Laplacian mode of eigenvalue $\ell$ is $-[\mu+K\ell]v$ with $\mu=0.8-0.1\log A^2$ and $K=1+\lambda A^2$. The explicit update with frozen coefficients has $4\sin^2(\omega h/2)/h^2=\mu+K\ell$. This is an instantaneous test because a generic homogeneous background evolves.

Independently differencing the nonlinear forces, we fitted the intercept and slope on the constant and first $w$ modes. All remaining one-axis cosine modes in $x,y,w$ agreed to within $2.74\times10^{-10}$ in acceleration coefficient. At amplitudes 0.5, 1 and 2 the fitted slopes were 1.05, 1.20 and 1.80. The original rule gave one in each case. The square roots, approximately 1.025, 1.095 and 1.342, are formal continuum wave speeds. A massive lattice packet has a wavelength-dependent group speed.

For a concrete consistency test, restrict to disturbances independent of $z$ so the three moves act as ordinary spatial translations. In a long-wavelength description with slowly varying coefficients, the quadratic kinetic terms are $(v_t^2-K|\nabla v|^2)/2$. In three spatial dimensions the metric
$$
ds^2=-K^{3/2}dt^2+K^{1/2}d\mathbf x^2
$$
gives exactly those kinetic terms in the minimally coupled scalar action using the original field normalization. Its volume factor is $K^{3/2}$. A scalar of fixed proper mass would then require $\mu/K^{3/2}$ to be constant. The three values are **0.8724, 0.6086 and 0.2739**. Thus even this sector needs an additional varying mass term or changed assumptions. A cone alone cannot fix a conformal factor. The calculation tests this specific action and normalization, without excluding all metric interpretations. The finite graph does not establish a continuum limit.

The role of the arithmetic coordinate also matters. Apply the tangent acceleration to $\exp(2\pi i k z/5)$, treating real and imaginary parts as separate probes. Project back to the same central Fourier label at each $(x,y,w)$. For a background $1+0.5\cos(2\pi w/9)$ the fraction of squared acceleration norm outside that label was below $10^{-30}$ for labels 0, 1 and 2. The symmetry under $z$ translation explains this. With $1+0.5\cos(2\pi z/5)$, the corresponding fractions were 10.49%, 1.07% and 1.25%. Even the original rule mixes labels in this case, giving 0.862%, 0.058% and 0.058%. Mixing limits a description in terms of independently propagating arithmetic species. It does not by itself disprove common geometry.

## Energy and the cost of enforcing it exactly

The continuous-time equations conserve $E$ by the chain rule. The explicit step only approximates this conservation law. With the same spatial lump and zero initial velocity, the velocity Verlet form of the update had peak relative energy deviations of 1.313%, 0.352% and 0.098% through time 3.2 as the step fell from 0.2 to 0.1 to 0.05.

A second control solves
$$
u'-u=h(p'+p)/2,\qquad p'-p=-h\,\bar\nabla V_{\mathrm{total}}(u,u')
$$
with a discrete gradient satisfying $\bar\nabla V_{\mathrm{total}}\cdot(u'-u)=V_{\mathrm{total}}(u')-V_{\mathrm{total}}(u)$. Site terms use secant slopes. Bonds use the exact product difference $\Delta(Kd^2)=\bar K\Delta(d^2)+\overline{d^2}\Delta K$, with bars denoting endpoint means in time. The energy differences cancel. At step 0.2 the peak relative deviation was $2.23\times10^{-15}$ or less in 16 steps, requiring 12–14 fixed-point iterations each.

There is a locality cost. In a frozen quadratic control with positive Hessian $H$ at $A=1$, an initial velocity impulse gives first-step displacement $h(I+h^2H/4)^{-1}\delta_0$. This inverse has positive entries throughout the connected graph by the convergent adjacency matrix series. An independent 40-iteration evaluation gave a maximum displacement $4.58\times10^{-5}$ at distance two in one step. This implicit method therefore changes the causal support. The front test above applies only to the explicit rule.

Run `python3 run.py` to regenerate `results.json` with the Python standard library. These experiments concern one real field and a supplied bond law. They supply neither an independent clock species nor an equation that sources geometry from conserved stress and energy.

# Does a moving kink follow a point geodesic?

**Result.** On a prescribed static metric, the measured transit approaches the timelike geodesic value as the kink narrows. At width $1/8$ the extrapolated kink arrives about $0.000248$ coordinate time units early over a trip of $50.439169$. The finest individual mesh predicts a late arrival. Resolving discretization separately from physical width is necessary even when energy drift is tiny.

## Point and field predictions

Use $ds^2=-N(x)^2 dt^2+dx^2$ with $N=1-0.25\operatorname{sech}^2(x/6)$. Start at $x_0=-12$ with local velocity $v=0.4$ measured by static observers. Set $\gamma=(1-v^2)^{-1/2}$. A point geodesic conserves energy per rest mass $e=N(x_0)\gamma$. Normalizing the four-velocity gives $dx/dt=N\sqrt{1-N^2/e^2}$ on the outgoing branch. The predicted coordinate transit is

$$
T_{\rm point}=\int_{-12}^{12}\frac{dx}{N\sqrt{1-N^2/e^2}}=50.4391688840.
$$

The two endpoints have equal lapse, so the predicted final local speed is also 0.4. Simpson quadrature with 8192 and 16384 panels agrees to within $10^{-9}$.

Choose the minimally coupled classical sine-Gordon field, with width $\ell$ and overall action factor $\ell$ to hold the flat-space rest energy fixed at 8. Its equation and conserved Killing energy are

$$
u_{tt}=N\partial_x(Nu_x)-N^2\ell^{-2}\sin u,
\qquad
E=\ell\int\left(\frac{u_t^2}{2N}+\frac N2 u_x^2+
\frac{N}{\ell^2}(1-\cos u)\right)dx.
$$

Differentiation and integration by parts give only the boundary flux $\ell N u_tu_x$. This vanishes for fixed vacuum boundaries. The spatially varying lapse breaks spatial translation symmetry. No assumption of conserved coordinate momentum is needed.

Prepare $u=4\arctan\exp(s)$ with $s=\gamma(x+12)/\ell$ and $u_t=-vN(x)u_x$. This fixes the same local velocity across the prepared profile. The measured center is the crossing $u=\pi$. The initial field energy on the line has an independent prediction,

$$
E_0=4\gamma\int N(x_0+\ell s/\gamma)\operatorname{sech}^2s\,ds
=8e+\frac{\pi^2 N''(x_0)}{3\gamma}\ell^2+O(\ell^4).
$$

Here $\int s^2\operatorname{sech}^2s\,ds=\pi^2/6$ over the line, obtained by expanding the positive-half-line kernel in exponentials. The predicted quadratic coefficient is $-0.00529032$. The extrapolated width-$1/8$ energy gives $(E_0-8e)/\ell^2=-0.00529170$. The matching conditions are center position and velocity. Finite width changes the launch energy slightly.

## Independent evolution and numerical uncertainty

Run `python3 run.py` with a C++17 compiler. The embedded solver uses the centered spatial flux $N_{i+1/2}(u_{i+1}-u_i)/h$, leapfrog time step $h/2$ and a second-order Taylor start. It fixes vacuum endpoints at $\pm32$. Linear interpolation locates the moving crossing and its passage through $+12$. The code samples energy every $\ell$ coordinate time units and at arrival, using centered time derivatives and squared face gradients. The geodesic is used only for comparison.

For each width take $h=\ell/m$ with $m=8,16,32,64$. Extrapolate $T_*=(4T_{64}-T_{32})/3$. The spread column is the absolute change from the extrapolation using 16 and 32. It estimates sensitivity to resolution and is not a rigorous error bound. The last three meshes give observed temporal transit convergence orders 2.0021 to 2.0023.

| Width | Raw $T_{64}$ | Extrapolated $T_*$ | $T_*-T_{\rm point}$ | Spread | Extrapolated $E_0$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 50.428510 | 50.427872 | −0.011297 | 0.0000037 | 8.569175 |
| 1/2 | 50.436106 | 50.435468 | −0.003701 | 0.0000039 | 8.573215 |
| 1/4 | 50.438828 | 50.438190 | −0.000978 | 0.0000040 | 8.574212 |
| 1/8 | 50.439558 | 50.438921 | −0.000248 | 0.0000039 | 8.574460 |
| Point | | 50.439169 | 0 | | 8.574543 |

On the finest meshes the maximum sampled relative energy drift is below $2.45\times10^{-7}$. Arrival local velocities range from 0.400009 to 0.400280. Increasing the box to $\pm48$ changed transit by less than $2\times10^{-10}$ for the two tested cases $(\ell,m)=(1,32),(1/4,16)$. Changing the initialization instead to $u_t=-vN(x_0)u_x$, preserving the center velocity while imposing uniform coordinate velocity, shifted transit by $-0.015826$ at width 1 and $-0.0002405$ at width $1/8$ on the 16-cell mesh. Preparation effects are comparable to the finite-width signal.

## Meaning of the limit

Successive halvings at the two smallest widths reduce the extrapolated time discrepancy by a factor of 3.94, consistent with a leading quadratic correction. A conditional argument explains the point limit. Suppose the conserved field stress tensors converge weakly to a nonzero symmetric measure concentrated on a smooth timelike worldline with smooth density. Testing its covariant divergence against one-forms that vanish on the curve but have arbitrary normal derivatives forces the first tensor index to be tangent. Symmetry then gives $T^{ab}=mU^aU^b$ times proper-time measure on the curve. Testing with arbitrary one-forms gives $\nabla_U(mU)=0$, so $m$ is constant and the curve is geodesic. This assumes concentration without a surviving radiative component and that the measured center tracks the limiting support. The simulation tests these predictions through transit and energy. It does not prove concentration or a convergence rate. The metric and universal minimal coupling were supplied, and backreaction was excluded.

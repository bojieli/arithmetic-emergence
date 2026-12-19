# Does the free lattice stress survive the logarithmic interaction?

**Energy conservation survives exactly. Momentum conservation fails on a periodic ring as small as three sites.** For this stress tensor, the integrated absolute momentum defect nevertheless goes to zero at least linearly with spacing if the discrete gradient energy stays bounded. This includes some families with wavelengths of only a few cells.

## Local balance from the equation of motion

Use continuous time, spacing $h$, periodic boundaries and a complex field $u$ viewed as two real components. A dot product is the real Euclidean pairing of those components. The logarithmic equation and its potential are
$$
\ddot u=\Delta_h u-F(u),\quad
V(u)=\tfrac12|u|^2(1+\alpha-\alpha\log |u|^2),\quad
F(u)=\nabla V=(1-\alpha\log |u|^2)u .
$$
Set $\alpha=0.1$ and extend $F,V$ continuously at zero. An additional constant mass squared, as for a fixed internal harmonic, cancels from the defect below.

Use the free lattice tensor with its quadratic potential replaced by $V$. Let $v=\dot u$, let $u_i$ denote the neighbor in direction $i$, and use $u_{ij}$ for two successive steps. The site energy and edge flux are
$$
E=\tfrac12|v|^2+V(u)+G,\quad G=\frac1{4h^2}\sum_{j,\pm}|u_{\pm j}-u|^2,
\qquad J_i=-\frac{(u_i-u)\cdot(v_i+v)}{2h}.
$$
The diagonal stress at a site and shear at a square center are
$$
S_{ii}=\tfrac12|v|^2-V(u)-G+\frac{|u_i-u_{-i}|^2}{4h^2},
\qquad S_{ij}=\frac{|u_{ij}-u|^2-|u_i-u_j|^2}{4h^2},\quad i\ne j.
$$
Use differences across adjacent values with the result at the midpoint. Differentiate in time and substitute the equation of motion. The kinetic and nearest-neighbor terms cancel as in the free case. The potential contributes $v\cdot F$ to the energy derivative, canceling the force term exactly. For momentum the force enters at both ends of an edge while the stress supplies a potential difference. Thus
$$
\dot E+\mathrm{div}_h J=0,\qquad
\dot J_i+(\mathrm{div}_h S)_i=R(u,u_i),\qquad
R(x,y)=\frac{(y-x)\cdot[F(x)+F(y)]/2-[V(y)-V(x)]}{h}.
$$
This is the trapezoidal integration error along a straight segment in field space, divided by $h$. It vanishes for quadratic potentials and for any edge whose endpoint amplitudes agree.

A direct calculation on random complex initial data on a periodic $7^3$ grid with $h=0.7$ gave maximum absolute energy residual $2.67\times10^{-15}$ or less. The largest momentum residual was 0.19635. The independently evaluated formula agreed within $7.33\times10^{-15}$. With $\alpha=0$ or constant modulus the largest momentum residual was below $7\times10^{-15}$.

## A counterexample to exact repair by changing the spatial stress

Take three sites $(0,1,2)$ at rest, unit spacing and periodic closure. Sum $R$ around the ring. The potential differences telescope, leaving
$$
\frac{dP}{dt}=F(1)-\tfrac12 F(2)=\alpha\log4=0.1386294361,\qquad P=h\sum_i J_i.
$$
Every periodic stress divergence sums to zero. Thus no change to spatial stress alone can restore exact conservation for this momentum density. A different density, equation of motion or additional degrees of freedom would require a separate test.

Fourth-order Runge–Kutta evolution to time 0.4 gave $P=0.03927340579$ from zero. Doubling the step count from 400 to 800 changed the result by less than $1.6\times10^{-11}$. Absolute energy drift at 800 steps was below $1.6\times10^{-14}$. The exact initial derivative already rules out a time integration artifact.

## A bound that includes zeros and high harmonics

Writing $a=|x|$ and $b=|y|$, direct substitution yields
$$
2h R/\alpha=a^2-b^2+(x\cdot y)\log(b^2/a^2).
$$
Use the continuous limit at a zero endpoint. Reverse the edge if necessary so $b\ge a>0$. Write $r=b/a$ and $c=(x\cdot y)/(ab)$. Then
$$
2h |R|/(\alpha a^2)=r^2-1-2rc\log r,\qquad
|x-y|^2/a^2=(r-1)^2+2r(1-c).
$$
The first expression is nonnegative since $2r\log r\le r^2-1$. For $1\le r\le 5/2$, use $r\log r\ge r-1$ and $\log r\le1$ to bound it by the second. For $r\ge5/2$, it is at most $2(r^2-1)\le5(r-1)^2$. Hence in any spatial dimension $d$,
$$
h^d\sum_{\text{edges}}|R|
\le 5\alpha h\,E_{\mathrm{grad}},\qquad
E_{\mathrm{grad}}=\frac{h^d}{2h^2}\sum_{\text{edges}}|y-x|^2
$$
where each edge is counted once. This gives a weak conservation limit for bounded gradient energy. If that bound holds uniformly in time, it also bounds total momentum drift over fixed time intervals. The logarithmic potential is unbounded below at large field, so energy conservation alone does not supply this hypothesis.

## Numerical refinement

On a ring of length $2\pi$ use 32 to 4,096 sites in powers of two. These are instantaneous spatial balance tests on specified initial fields. The observed rates use the two finest grids.

- For $f(x)=1+0.42\sin x+0.15\sin(2x+0.23)+0.16i\cos(3x+0.2)$, which stays away from zero, the RMS defect fell from $1.79\times10^{-4}$ to $1.12\times10^{-8}$. The observed order was 2.000, consistent with cubic local trapezoid error divided by $h$.
- For $\sin x$ with exact zeros the peak order was 1.000 and RMS order 1.500. On an edge starting at a node the magnitude is $\alpha\sin^2(h)/(2h)$. Signed integration nearly cancels the errors by symmetry.
- Repeating the eight samples $f(2\pi j/8)$ at every grid resolution gave RMS error growing as $1/h$. Gradient energy grew from 9.60 to 157,365. This family violates the bound's uniform-energy hypothesis.
- Multiplying those eight samples by $h$ held gradient energy fixed at 0.37029. The integrated absolute defect fell from 0.001412 to 0.00001103, exactly first order up to rounding. The log terms proportional to $\log h$ cancel in the defect. This example shows the order of the general bound is sharp.
- The four-cell phase pattern $i^j$ has constant modulus. Its defect was exactly zero throughout.

A nonzero divergence permits coupling to pure gauge shifts of a linear spin-two field. The bound suppresses that coupling for bounded test functions in the stated limit. It supplies no uniform bound on a singular gravitational propagator near a pole. Recovering a propagating gravitational mode and its backreaction remains a separate problem.

Reproduce with `python3 run.py`. The script uses the Python standard library and seed 26057.

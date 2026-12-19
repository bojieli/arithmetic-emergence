# What speed can a detector actually see?

At fixed physical separation one, a detector set to 0.10 recorded the arrival of a neutral step at time 0.92049 with spacing 1/16 and 0.998088 with spacing 1/4096. The amplitude at time 0.9 fell from 0.06793 to approximately $9.67\times10^{-114}$. Every fixed spacing permits an early response. For this preparation the limiting front speed is one.

Changing the dynamics can separate signal propagation from sound. In the model with gyroscopic coefficient −4 the low-frequency sound speed is 1/3. The sharp signal still arrived near time one. A second test with a bounded initial gradient illustrates a separate issue. Smoothing the step over a fixed width of 1/4 shifts the predicted reading of the same detector to 1.025. We measured 1.024978 at spacing 1/4096.

## Preparation and observable

Use the round 13 equation $\psi_{tt}+i b\psi_t=\Delta_h\psi-(|\psi|^2-1)\psi$. Take its linear response about one, writing $\psi=1+\epsilon(u+iv)$ and sending ε to zero first. The graph has three spatial moves X,Y,W and their inverses. A Y move also adds x to an internal coordinate modulo p. Along W the two real amplitudes in a transverse eigenmode satisfy
$$
u_{tt}=\Delta_{W,h}u-(\mu+2)u+b v_t,\qquad
v_{tt}=\Delta_{W,h}v-\mu v-bu_t.
$$
Here μ is the squared transverse rest frequency at b = 0. The neutral, transversely uniform sector has μ = 0. The first harmonic uses the lowest eigenfunction of the central character $\exp(2\pi i z/p)$ at zero transverse Bloch momentum. We can take its real part. Set $h=1/j$, $p=12j^2$ and observe at W index j. This keeps physical separation and the area per internal cycle fixed across changes of graph.

Initially v is two for negative W, one at the boundary and zero for positive W. All other fields and time derivatives vanish. The detector reads the norm of the two mode amplitudes, with 0.10 corresponding to ten percent of the outgoing continuum jump for a sharp neutral front. This is an extended planar preparation. The sharp step has increasing gradient energy per transverse area under refinement. The ramp control averages shifted steps over a physical width of 1/4 behind the boundary with trapezoidal weights. It has a bounded gradient. In the neutral continuum wave equation the right-moving half of that ramp reaches 0.10 at $1+0.10/4$. All comparisons use linear response units.

## Why the precursor disappears

There is an energy estimate independent of the Bessel calculation. Collect the two velocities at each site, both forward differences divided by h at each edge, and the two displacements multiplied by $\sqrt{\mu+2}$ and $\sqrt\mu$, respectively. Their time evolution is skew-symmetric in this energy norm. Weight the vertex components by $e^{\alpha x}$, where x is physical position along W and $\alpha>0$. Weight edge components at their midpoints. Only the interactions across W edges contribute to the symmetric part of the weighted generator. The absolute entries of each velocity to gradient coupling are $\sinh(\alpha h/2)/h$. Each row and column in this coupling sees at most two such entries. Consequently the norm grows at most as $\exp[2t\sinh(\alpha h/2)/h]$. The same estimate applies to a general transversely localized disturbance on the full graph since all remaining couplings have equal W weights on their endpoints.

Integrating velocity at a detector initially at rest at distance D gives a displacement bound of the initial weighted norm times
$$
t\exp[-\alpha D+2t\sinh(\alpha h/2)/h].
$$
For $0<t<D$, set $\alpha=2\,\mathrm{acosh}(D/t)/h$. The exponential factor is
$$
\exp[-(2D/h)\eta(t/D)],\qquad
\eta(z)=\mathrm{acosh}(1/z)-\sqrt{1-z^2}>0 .
$$
For the reduced step at fixed $t/D<1$ the initial weighted norm grows at most polynomially in $1/h$. This proves exponential suppression outside the limiting axial cone for both b values and bounded μ. The estimate is directional and concerns the specified graph spacing and time normalization. Suppression alone gives an upper bound on signal speed.

## Exact neutral signal and first crossing

For $b=\mu=0$ on the infinite line a displacement localized at index zero gives the displacement kernel $J_{2j}(2t/h)$ by expanding $\cos[(2t/h)\sin(q/2)]$ in [Bessel functions](https://dlmf.nist.gov/10.12). Summing the initial step gives
$$
V_j(t)=J_n(x)+2\sum_{m>j}J_{2m}(x),\qquad n=2j,\quad x=2t/h.
$$
The derivative with respect to x telescopes to $nJ_n(x)/x$. The leading term at small x is $(x/2)^n/n!$, positive at every finite separation for sufficiently early positive times. Up to $x=n$, $J_n$ stays positive since $(xJ_n')'=(n^2/x-x)J_n$ and the small-x solution increases there. Thus both reported early neutral detector crossings are unique.

For fixed $0<t<1$, the [large-order expansion](https://dlmf.nist.gov/10.19) gives $-\log V_j(t)/(2j)\to\eta(t)$. Indeed the first Bessel term has that exponent and the derivative integral gives a matching upper bound. At time 0.9 the measured rate was 0.031766 for j = 4096, against 0.031255 in the limit.

At $t=1-yj^{-2/3}/2$ with fixed $y\ge0$, the transition expansion in the [same reference](https://dlmf.nist.gov/10.19#iii) gives $j^{1/3}J_{2j}(2jt)\to\mathrm{Ai}(y)$. Inserting it into the derivative integral yields
$$
V_j(1-yj^{-2/3}/2)\ \longrightarrow\
\int_y^\infty\mathrm{Ai}(s)\,ds .
$$
For control of the integration tail, shift the angular Bessel contour at argument $nz$ by imaginary height $\mathrm{acosh}(1/z)$. Taking absolute values and using $1-\cos q\ge 2q^2/\pi^2$ on $[-\pi,\pi]$ gives $|J_n(nz)|\le C e^{-n\eta(z)}(n\sqrt{1-z^2})^{-1/2}$. On $1/2\le z<1$, rescaling therefore bounds the derivative integrand by a constant times $s^{-1/4}e^{-c s^{3/2}}$ since $\eta(z)\ge c'(1-z)^{3/2}$. Below 1/2, $-\eta'(z)=\sqrt{1-z^2}/z$ bounds the integrated contribution exponentially. This justifies taking the transition limit under the integral.

At the front the predicted value is [one third](https://dlmf.nist.gov/9.10), compared with 0.333637 measured. The 0.10 crossing satisfies $1-t_{0.10}\sim0.4891123 h^{2/3}$. At the finest spacing the scaled coefficient was 0.489516 and the last two spacings gave convergence exponent 0.66736. For 0.01 the predicted and measured coefficients were 1.21114 and 1.21038. We obtained the predicted coefficients separately by integrating the Airy power series from zero to y and subtracting from one third. The exponent describes this sharp preparation at fixed fractional threshold.

## Do the clock sector and sound agree?

For harmonic one, the transverse dimensionless operator has diagonal $2+4\sin^2(\pi x/p)$ and two off-diagonal entries −1. Its lowest eigenvalue divided by $h^2$ gives μ. We bracket it by cutting links outside $|x|\le10j$ for the lower bound and imposing zero exterior values for the upper bound. The discarded exterior potential has minimum above the trial upper bound. Ground-state reflection symmetry reduces the central calculation to a tridiagonal half interval with first hopping $-\sqrt2$. Bisection on positive pivots gives coincident endpoints to displayed precision. At j = 1024 the computed value was 0.523598743. The brackets use floating point without directed rounding.

At W momentum q set $K=\mu+4\sin^2(q/2)/h^2$. The two branches obey
$$
s_\pm=\omega_\pm^2=K+1+b^2/2\pm\sqrt{(1+b^2/2)^2+b^2K}.
$$
For each unit v displacement with zero initial velocities, the v response is the sum of cosines with weights $(s_+-K)/(s_+-s_-)$ on the lower frequency and $(K-s_-)/(s_+-s_-)$ on the upper. The u response is
$$
\frac{b K}{s_+-s_-}
\left(\frac{\sin(\omega_+t)}{\omega_+}-
\frac{\sin(\omega_-t)}{\omega_-}\right).
$$
The neutral small-momentum sound speed is $(1+b^2/2)^{-1/2}$. High physical momenta with $1\ll |q|/h\ll1/h$ instead approach speed one because the principal second derivatives remain unchanged. Both branches contribute to the sharp step.

At j = 1024 the 0.10 crossings were 0.995176 and 0.995179 for b = 0 with harmonics zero and one. For b = −4 they were 0.995204 and 0.995207. The corresponding sound travel times for the neutral sector are one and three. A low-frequency speed inferred from a dispersion curve can fail to predict a sharp disturbance.

## Reproduction and numerical scope

Run python3 run.py with the standard library. It writes results.json. Downward Miller recursion sums the Bessel series normalized by $J_0+2\sum_{k>0}J_{2k}=1$. Raising the starting order by eight times $(2j)^{1/3}$ changed the neutral 0.9 and 1.0 samples by less than $1.3\times10^{-14}$ relatively. Very small tails use that recurrence. Ordinary Fourier cancellation at amplitudes near $10^{-15}$ is dominated by roundoff.

An independent periodic calculation uses an interval of length eight with a second step four units away and evolves all Fourier coefficients analytically. Doubling its length changed sampled components by less than $8\times10^{-15}$ in norm. Neutral sharp crossings agreed with the Bessel calculation within $10^{-10}$ time units. The mixed-sector calculations locate a threshold by bisection and check 64 earlier samples. They do not rigorously exclude an unresolved earlier excursion. The ramp uses the same Bessel series with averaged weights and a numerical threshold. These results concern axial propagation of extended weak fields. They do not establish exact finite-spacing causality, nonlinear signal limits, rotational invariance or a universal spacetime geometry.

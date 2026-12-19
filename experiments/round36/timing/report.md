# Does a magnetic phase change the distance measured by a pulse?

In the linear continuum wave model, the first possible signal travels one unit of distance per unit of time in every direction. Two receivers seven units away can still infer distances of 7.007 and 7.834 from the first appreciable pulse peak. The discrepancy depends on the winding, direction, source spectrum and receiver.

## The wave law determines the front

Use the continuous base limit of round 33's six-edge scalar wave in one fixed residue harmonic r, with $ph^2=12$ and $B=2πr/12$. Let the source at the origin be $f(t)δ^3(x,y,w)$ and impose zero past data. Use symmetric gauge,

$$
u_{tt}=[(∂_x-iBy/2)^2+(∂_y+iBx/2)^2+∂_w^2]u+f(t)δ^3.
$$

There is no central Laplacian, rest mass or logarithmic force in this experiment. The unit principal speed is part of the equation. In particular this calculation does not establish a universal speed for the nonlinear clocks. The spatially discrete continuous-time equation would have a different support property. Powers of its hopping operator connect sites at finite graph distance in the small-time Taylor series.

For this source the solution is axially symmetric. The angular derivative drops out and the evolution is the ordinary three-dimensional wave equation with a potential $V=B^2ρ^2/4$, where $ρ^2=x^2+y^2$. For detector distance $L=\sqrt{ρ^2+w^2}$ the retarded direct term is $f(t-L)/(4πL)$. Iterating the free retarded propagator against $-Vu$ can only add paths of total length at least L by the triangle inequality. On the cone, the convolution of two free retarded shells is a bounded step proportional to $Θ(t-L)$, as follows by integrating over the intermediate point in polar coordinates. V is bounded on each finite causal region. Further iterations add time integrations. Consequently the scattered response cannot cancel the direct delta function of an impulsive source. With a pulse that starts as $t^4$ the tail begins at order $(t-L)^5$ or higher. The support boundary is therefore exactly $t=L$. Changing gauge multiplies this point-source response by an endpoint phase, preserving its magnitude.

## A retarded calculation including the scattered field

For $b=|B|>0$ write $u_*=bρ^2/2$. The radial transverse eigenfunctions are proportional to $e^{-u_*/2}L_j(u_*)$ with Laguerre polynomials $L_j$. Substitution gives eigenvalues $b(2j+1)$ of the negative transverse covariant Laplacian. Their squared normalization factor is $b/(2π)$ from the radial measure. The axial outgoing Green function for each mode is $i\exp(ik_j|w|)/(2k_j)$. Thus with transform convention $\int e^{izt}f(t)dt$ and $\operatorname{Im} z>0$ the transfer scaled by $4πL$ is

$$
G(z)=ibL\sum_{j\ge0}e^{-u_*/2}L_j(u_*)\frac{e^{ik_j|w|}}{k_j},
\qquad k_j=\sqrt{z^2-b(2j+1)},\quad \operatorname{Im} k_j>0.
$$

The neutral control uses $G=e^{izL}$. We evaluate positive axial projections only, $|w|/L$ equal to 1 or 0.6. The latter has transverse projection 0.8. Both choices allow exponential truncation of the evanescent modes.

The source is $\sin^4(πt/D)e^{-ict}$ during $0<t<D$, zero otherwise. Choose duration D of 1.5 or 3 and angular carrier frequency c of 3 or 9. Compare an ideal sensor with a causal receiver whose impulse response is $25t e^{-5t}Θ(t)$. This two-pole filter attenuates high frequencies and preserves the support boundary. It still has a nonzero high-frequency response. Compute the envelope of the complex filtered field through time 14 for harmonics 0, 1 and 4 and distances 3, 5 and 7.

## What an observer would infer

Compare four timestamps. Use first crossings of 1% and 10% of the recorded amplitude maximum, the first local maximum exceeding 10%, and the largest amplitude in the window. These are retrospective markers requiring the full record. The last marker falls on the right endpoint in two of 120 records and should be interpreted only as a window maximum. Clocks share a time unit. An unknown constant launch offset can be calibrated by subtracting the marker time minus known distance from a neutral reference at distance three.

For harmonic four, D of three, carrier nine and the causal receiver, this first-peak procedure gives errors of +0.007 along W and +0.834 on the tilted ray at distance seven. Over the eight direction, duration and carrier combinations at that distance and harmonic, median absolute distance errors are 0.071, 0.215, 0.664 and 2.022 in marker order. At harmonic one they are 0.0024, 0.0024, 0.035 and 0.035. The early threshold is sensitive to noise and gain limits, which are absent here.

A separate test estimates a common timing offset from the mean marker excess above distances three and five for each direction, pulse and harmonic. On the held-out distance seven, the four median errors for harmonic four and the causal receiver remain 0.052, 0.173, 0.529 and 1.150. A constant offset cannot absorb all the distance-dependent distortion. A single arrival alone cannot determine unknown emission time and distance separately.

## Strict bandwidth and early signals

A signal confined to a compact frequency band is analytic in time by expanding its Fourier integral in a convergent power series. Vanishing on a whole half-line would make it zero everywhere. To demonstrate the consequence, apply an ideal rectangular passband of half-width $2π/D$ about the carrier to the **free** waveform. Convolving the translated envelope with the corresponding two-sided sinc kernel produces 7.84% of its filtered midpoint amplitude at $t=L-0.1D$. That apparent early arrival uses future samples. It cannot be used as a causal ranging measurement.

## Checks and reproduction

Run `python3 run.py` with a C++17 compiler. The program compiles `retarded.cpp` in a temporary directory and writes `results.json`. For the primary quadrature use spectral step $2π/52$, maximum real angular frequency 95, contour height 0.4, mode cutoff $|w|\operatorname{Im}k_j>41$ and time step 1/160. A second calculation uses $2π/40$, 65, 0.5, 32 and 1/80 respectively. The largest marker change is below 0.00032. The free unfiltered envelope error and the largest spurious pre-front amplitude are each below $4.6\times10^{-7}$ in direct-ray units. An independent integral of the round 33 magnetic heat kernel against $e^{-t}$ gives the resolvent at $z=i$, agreeing to $4.2\times10^{-17}$ absolute error. These numerical checks support the finite-pulse estimates. The exact support argument comes from the wave equation.

# Does changing local density generate a long-range static field?

The density response is exponentially screened. At distance eight the scaled response $4\pi rG$ is 0.00002873, against 1.00411 for the unscreened comparison. A weak compact static density source therefore fails to produce the inverse-distance potential required for Newtonian gravity through this channel. This conclusion concerns linear response about the uniform state.

## A probe and two possible channels

Use the common rule $i\dot\psi=-\Delta\psi+(|\psi|^2-1)\psi$ at unit spacing on the six-neighbor graph with central period 12. Introduce an infinitesimal external potential $-\epsilon S\psi$ to measure static susceptibility. This is an external perturbation, with no mechanism assumed for its production by matter. Take $\psi=1+\epsilon(u+iv)$ with real u and v, returning to one at infinity. For a stationary solution, the terms of first order give
$$
(-\Delta+2)u=S,\qquad -\Delta v=0,\qquad
|\psi|^2=1+2\epsilon u+O(\epsilon^2).
$$
Thus the density response per twice the source strength is u. The phase sector has a gapless operator, but the real potential supplies no source for v. The comparison solves $-\Delta G_0=S$ as if there were such a source. A phase change by itself leaves density unchanged to first order. An additional coupling argument would be needed to make a phase perturbation act universally on matter.

The screening conclusion extends to individual vertices of the full graph. Let B be the adjacency operator. The amplitude inverse is $(8I-B)^{-1}=\sum_{n\ge0} B^n/8^{n+1}$. At graph distance d, terms with fewer than d steps vanish. There are at most $6^n$ paths of length n, so the Green function is at most $(3/4)^d/2$. This bound uses only the degree, without any continuum approximation.

## Quantitative test on the infinite lattice

For a more precise measurement, set S to one at the origin in X, Y, W for all twelve internal residues, and zero elsewhere. States independent of the internal coordinate remain so, reducing the graph exactly to the infinite cubic lattice. For $(-\Delta+s)G_s=S$ with $s=0,2$, the Fourier denominator is $s+4\sum_j\sin^2(k_j/2)$. At fixed transverse momenta, the decaying solution of the one-dimensional difference equation in X gives
$$
G_s(r,0,0)=\frac{1}{\pi^2}\int_0^\pi\!\int_0^\pi
\frac{e^{-rq}}{2\sinh q}\,dk_y\,dk_w,\quad
\cosh q=1+\frac{s}{2}+2\sin^2(k_y/2)+2\sin^2(k_w/2).
$$

For s positive the minimum exponent is $q_0=\operatorname{arcosh}(1+s/2)$. Near zero transverse momentum, $q=q_0+|k|^2/(2\sinh q_0)+O(|k|^4)$. Integrating the leading Gaussian gives $G_s\sim e^{-rq_0}/(4\pi r)$. For s zero, $q\sim |k|$ and radial integration gives $G_0\sim1/(4\pi r)$. The measured logarithmic decay rate of $rG_2$ from 64 to 65 is 1.317069, compared with the asymptotic 1.316958. The scaled massless response at 64 is 1.000061.

Run python3 run.py to regenerate results.json. Divide the integration square into symmetric triangles and set $k_y=\pi u,\ k_w=\pi uv$ on one triangle. The Jacobian cancels the integrable singularity in the massless case. Gauss–Legendre quadrature with 48 and 96 points per variable differs by less than $6\times10^{-14}$ relatively over all 66 sampled distances in both cases. The origin residual $|(6+s)G_s(0)-6G_s(1)-1|$ is below $2\times10^{-15}$. These are numerical consistency checks. The exact screening statement follows independently from the path bound.

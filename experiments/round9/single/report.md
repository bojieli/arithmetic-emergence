# Can the same logarithmic field alter its own signal front?

Keep the exact six-neighbor graph and logarithmic equation of the magnetic packet study. Use unit spacing and step 1/4. At each vertex update the complex amplitude by
$$
\phi_{t+1}=2\phi_t-\phi_{t-1}+r\left[\sum_{y\sim x}\phi_t(y)-6\phi_t(x)-F(\phi_t(x))\right],
\qquad r=1/16,\quad F(u)=(1-\log |u|^2)u.
$$
Spatially constant solutions of amplitude A have phase advance $2\arcsin(\sqrt{r(1-\log A^2)}/2)$. Use A = 0.1, 0.5, 1 and periods 5, 8, 12. Perturb the real component at the origin at tick zero, holding the previous frame fixed. The code evolves the exact tangent equation for ten ticks. For unit phase e the local derivative on perturbation u is $(1-\log A^2)u-2e\,\mathrm{Re}(\bar e u)$.

**Front theorem.** For a vertex at graph distance d, no signal arrives earlier than tick d. At d the tangent signal is exactly $r^d$ times the number of shortest paths. Indeed, all on-site terms multiply zero perturbations at that vertex before the first arrival. Only the neighbors one step closer contribute. This induction works for arbitrary local forces with defined derivatives and fixed equal positive edge coefficients. Direct differences between two finite-amplitude solutions obey the same first-arrival identity, even at field zeros.

All 94,182 first-arrival comparisons (counting repeated configurations) agreed exactly with breadth-first path counts. At period 5 the absolute tangent response at the origin on tick ten was 0.35835, 0.26268 and 0.29481. Later signals depend on the background. An earliest nonzero lattice response can be much smaller than a detectable wave. This result concerns the microscopic front. A long-wavelength group velocity or a clock made from the field may still change.

**Independent stability question.** In the continuous-time equation on the same spatial graph, take a homogeneous rotating field of frequency ω and amplitude $\exp((1-\omega^2)/2)$. Perturb it in its rotating frame by real and imaginary components u,v in a spatial mode of negative-Laplacian eigenvalue K. Such modes exist using W alone, with $K=4\sin^2(k/2)$. The linear equations are
$$
u''-2\omega v'+(K-2)u=0,\qquad v''+2\omega u'+Kv=0.
$$
Squared oscillation frequencies s satisfy $(K-2-s)(K-s)-4\omega^2 s=0$. The product of the roots is negative for $0<K<2$, so a growing perturbation always exists in that band. An RK4 integration initialized on the growing eigenvector checks the rates for nine cases. At ω = 2, K = 1 the amplitude grows by a factor 12.1236 in ten units in linear theory. This concerns a homogeneous rotating state. It says nothing about the stability of the localized Gaussian at fixed charge. The continuous-time result is separate from the finite-step front calculation.

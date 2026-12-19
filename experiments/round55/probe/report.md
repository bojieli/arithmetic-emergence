# Why a passive probe can move inward while energy flows outward

The 28-cycle drive produced a consistent inward kick in three kinds of probe. The immediate force per unit probe intensity was close to $-0.1/r$ from radius 8 to 32. The same run carried energy outward. Both results follow naturally from a radiating wave and a logarithmic restoring force. Changing the drive frequency or the initial background disrupted the apparent universality. The tests found no dominant inverse-square attraction independent of the probe and source.

## What is being measured

Use the round 52 graph. A micro step X or W advances its own index, Y advances its index and adds x to z modulo five. In each axis the long steps are five micro steps. The positive spatial Laplacian L has weight one on each long link and 0.25 on each short link. The spacings are one and 0.2, with time step $\tau=0.2$.

Use the round 53 continuous compact Gaussian drives on a periodic cube of side 200. The frequency label counts cycles per 80 time units. The six drives are matched to a stored two-slice energy diagnostic of 0.01 at time 80. The source remains active, so energies and emission rates later need not agree.

For an unperturbed incident field U the passive probe is the derivative of the total field with respect to a separate infinitesimal launch. This removes the incident displacement and measures the interaction with it. The exact linearized equation is
$$
\delta_t^2 v=-Lv-sv,\qquad s=0.8-0.2\log |U|.
$$
The receiver has no effect on the drive to zeroth order. The background is constant in z. Each probe has transverse factor $V_q(x)\exp(2\pi i q z/5)$ for $q=0,1,2$, with two real quadratures represented as one complex field. The period-five V is the positive lowest eigenvector for the Y hopping phase $2\pi qx/5$ and X hopping. The corresponding short-hop eigenvalues are 0, 1.03355 and 1.38197. The long hops preserve this profile. Both nonzero q modes require internal resolution.

Initialize a Gaussian envelope of width 1.5 cut at radius four around W equal to the detector distance. The previous slice is the same profile multiplied by $e^{-i\phi}$ with $4\sin^2(\phi/2)/\tau^2=1+0.25\lambda_q$. The initial axial momentum vanishes. Each release lasts two time units, or ten ticks. The finite domain of influence grows by at most one spatial unit per tick. The local detector kernels retain that full domain. The background is evolved on its own full graph using exact reflection and permutation symmetries. In the prespecified releases at least 95.8% of final squared amplitude remained inside the initial radius.

## Exact impulse and two readouts

For the centered long-step derivative $D_W$ at spacing one define
$$
P_n=\tau^{-1}\Re\sum_j v_{n-1,j}^*D_Wv_{n,j},\qquad Q_n=\tau^{-1}\Im\sum_j v_{n-1,j}^*v_{n,j}.
$$
The real coefficient and Hermitian spatial operator preserve Q. This is the bilinear invariant of two quadrature solutions, without any assumption of physical electric charge. The axial derivative is skew and commutes with L. Substitution into the update gives
$$
\frac{P_{n+1}-P_n}{\tau}=\frac12\sum_j (s_j-s_{j+5W})\Re(v_j^*v_{j+5W}).
$$
Thus a spatially uniform restoring coefficient gives no impulse even when it changes in time. Positive P points away from the source.

The primary force-per-energy proxy is the ten-step impulse divided by two and by the initial frozen quadratic diagnostic
$$
E_0=\tfrac12[\|v_0-v_{-1}\|^2/\tau^2+\Re\langle v_{-1},(L+s_0)v_0\rangle].
$$
This E need not be conserved in a changing background. We also measure the centroid displacement of the local summands of Q, and the first-step impulse rate divided by the squared initial amplitude sum. These three quantities have different normalizations.

## Inward response of the radiating field

The main tests launch every tenth tick between times 200 and 240, with an earlier window 120 to 160. For the 28-cycle drive the visible mode at distances 8, 16, 24 and 32 gave mean force-per-energy proxies −0.004111, −0.001775, −0.001130 and −0.000816. The outward transfers through the corresponding detector cubes over the same window were +0.00534, +0.00535, +0.00536 and +0.00540. These are net energy amounts across whole surfaces. They have different units from the impulse proxy.

To check phase locking, a follow-up initiated releases at every tick for 22, 28 and 40 cycles. Each window then had 200 launches with overlapping histories, not independent random trials. The last launches finish up to 1.8 time units after the window. At 28 cycles the visible proxy was −0.004038, −0.001782, −0.001135 and −0.000742, with corresponding charge-centroid shifts −0.00804, −0.00382, −0.00269 and −0.00205. The product of squared distance and the force proxy varied from −0.258 to −0.760. This misses the prespecified 20% tolerance for inverse-square behavior.

A simple calculation explains why an inward response can arise. For an illustrative outgoing oscillation $U=A\cos(kr-\omega t)/r$ with slowly varying A, averaging over a full phase cycle gives
$$
\overline s=0.8-0.2\log |A|+0.2\log r+0.2\log 2 .
$$
The log singularity is integrable in this average. When A is constant and the packet spans a small fraction of r, the first-step force per unit intensity is approximately $-\partial_r\overline s/2=-0.1/r$, up to finite-step overlap and packet-width corrections. In the all-tick 28-cycle test, multiplying this first-step measurement by r gave values from −0.10764 to −0.09614 across **all twelve** mode and distance combinations. This calculation explains the scale of an observed effect. The log-envelope explanation was developed after inspecting the first schedule and checked on the denser one.

## Where universality fails

At 22 cycles the all-tick visible proxy at radius 16 was +0.001609, outward. At 40 cycles and radius 32 the visible response was −0.0000302 while the two internal modes gave −0.000612 and −0.000745. At the same drive and radius 16 the first and second internal responses were more than three times the visible one. The discrepancy persists after shifting the launch phases. These results violate the 10% probe-agreement criterion.

On a zero initial background reversing the drive reverses U and leaves s exactly unchanged. The main 28-cycle drive reversal produced identical responses. On a freely evolving background initially 0.001, averaging both source signs for that drive gave visible proxies −0.01349, +0.00249, +0.00709 and −0.00326. That control changes the background energy. The no-drive uniform control at 0.001 gave absolute force proxies below $1.28\times10^{-17}$. An exactly zero incident field has no finite linearized log coefficient. No vacuum derivative was assigned.

## Checks and limits

The maximum difference between the measured momentum change and integrated local force divided by initial energy was below $3.34\times10^{-17}$. The largest fractional Q discrepancy was $2.23\times10^{-16}$ or less. A separate calculation used the full nonlinear real five-residue dynamics for a finite q=1 packet at distance 16, launched at time 200 in the 28-cycle run. Projecting back onto q=1 rejects the uniform incident wave. At amplitude $10^{-10}$ the final momentum agreed with the infinitesimal response to relative error $4.83\times10^{-9}$. This checks one release. It cannot guarantee accuracy for finite probes across all log zeros.

This is a short-duration wave detector. The measurements describe coherent refraction rather than a universal acceleration of isolated particles. A smaller geometric contribution cannot be identified or excluded by these tests.

Run `python3 run.py` to analyze the raw detector traces and the copied round 53 flux reference. Two local analyses gave identical JSON. The GPU scripts are `sh launch.sh`, `sh extra.sh`, `sh phase.sh`, and `sh validate.sh` on the assigned cloudml host using GPU 2. The denser phase analysis reads `correct.txt`. An initial timing implementation also shifted the source ramp. It was discarded and rerun with only detector times shifted. The two local plans and hash files distinguish the original schedule and follow-up.

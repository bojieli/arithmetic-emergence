# Can two opposite magnetic clocks travel together?

For a slow launch and a strong local attraction, the pair advanced 8.538 units in 96 time units. The RMS radius grew from 1.773 to 1.785. At four times the launch speed, even the strongest tested coupling allowed the center to turn back. A high overlap between the two components alone is a poor test of sustained transport.

## New assumption

Use two complex fields in opposite internal harmonics +r and −r, rotating with the same sign of phase frequency. Their magnetic winding charges cancel when integrated, because the two phase charges are equal. Their separate global phase charges do not cancel. This is a two-field theory. Simply adding two harmonics of one logarithmic field would excite additional harmonics.

Set $ph^2=12$, $B=2\pi r/12$, $\alpha=0.1$ and $M=1+4\sin^2(\pi r/p)/h^4+\alpha$. The last α comes from factoring out a common Gaussian in the continuous longitudinal direction W. The base fields obey
$$
\partial_t^2 u_\pm=\Delta_{\pm B,h}u_\pm-
\left[M-\alpha\log s_\pm+\kappa\log(s_\pm/\bar s)\right]u_\pm ,
\quad s_\pm=|u_\pm|^2,\quad \bar s=(s_++s_-)/2 .
$$
The X edges are ordinary differences. Positive Y hops carry the signed phase $\exp(\pm i Bxh)$. The new coupling κ is chosen externally. It adds the potential density
$$
\kappa\sum_{\sigma=\pm}s_\sigma\log(s_\sigma/\bar s).
$$
For fixed total density this is nonnegative by convexity of $s\log s$ and vanishes for equal densities. It favors overlap without selecting a preferred phase. It remains finite for separated profiles and supplies no absolute confinement. At $\kappa=0$ the clocks evolve independently. At $\kappa=\alpha$ the force depends on the average intensity of both fields. Equal densities leave the magnetic rest solution unchanged. A common transverse Gaussian factor cancels inside the logarithmic ratio, so the longitudinal reduction is consistent.

## Preparation and observables

Let $\beta=(\alpha+\sqrt{\alpha^2+B^2})/2$ and $\omega^2=M+2\beta$. Each component starts at the origin with
$$
u_\pm=\exp[-\beta(\gamma^2 x^2+y^2)/2-i q x\mp iBxy/2],\qquad
\dot u_\pm=(\beta\gamma^2vx+i\gamma\omega)u_\pm ,
\quad q=\gamma\omega v .
$$
Here $\gamma=(1-v^2)^{-1/2}$ and v is the launch parameter. As in round 33 a transverse kick is not an exact boost in the fixed magnetic connection.

The reflection $u_-(x,y)=u_+(x,-y)$ is preserved by these equations. We solve within this exact symmetry sector. Consequently the total Y displacement is zero by construction. The tests concern X transport, separation and phase. Stability to asymmetric initial conditions, independent fluctuations, higher internal modes and unrestricted three-dimensional perturbations is untested.

For the positive component, X and Y are charge centroids using $\mathrm{Im}(\bar u_+\dot u_+)$. The pair center is (X,0) and charge-center separation is $2|Y|$. The reported radius is the RMS intensity radius of one field about its own intensity centroid. The overlap is $\sum|u_+u_-|/\sum s_+$. The phase clock reads half the unwrapped argument of $\sum u_+u_-\exp[2iq(x-X)]$. Opposite magnetic phases cancel pointwise. A second readout omits the slope correction. We quote the magnitude of each complex sum divided by $\sum s_+$ as its coherence. The slope correction uses the known launch q.

## Slow transport survives the longer test

At h = 1/4, r = 1 and v = 0.1, the unbound pair center was at −0.201 after 36 time units. At κ = 4 and 16 the centers were 2.794 and 3.194 respectively. Halving h gave 3.209 at κ = 16. Extending the h = 1/4 run at κ = 16 to time 96 gave the following checks.

* At all 193 samples the center advanced monotonically. The average speed was 0.08894 and the second-half speed was 0.08865. The maximum charge-center separation was 0.1744 and the minimum intensity overlap was 0.99979.
* Corrected and uncorrected phase rates divided by the continuum rest frequency were 0.994887 and 0.994878. Their minimum coherences were 0.99796 and 0.93676. Using the actually simulated resting pair with the same parameters gives corrected rate 0.995322.
* The comparison point clock on the measured center path gives 0.996017 by averaging $\sqrt{1-(\Delta X/\Delta t)^2}$ over half-unit intervals. The mismatch after rest calibration is about 0.000696. Internal relative motion and deformation can affect this comparison. No precision bound for the continuum limit follows from this run.

## Why overlap was insufficient

At v = 0.4 and h = 1/8, after 12 time units the uncoupled pair reached −0.612 and had overlap 0.284. At κ = 4 the center reached 3.038 with overlap 0.981. The dephased rate was 0.95353 against the path estimate 0.96446. A longer run at h = 1/4 reached a maximum of 3.332 at time 16.5 and fell back to 2.459 by time 36. The radius grew from 1.705 to 5.068 while the final overlap was still 0.979. Increasing κ to 16 delayed reversal until approximately time 23. At time 36 the radius had reached 5.815 with overlap 0.99745. The corrected and uncorrected phase readings now differ substantially and their coherences can be low. Neither provides a reliable moving clock in this state.

## Numerical controls

Run python3 run.py with a C++17 compiler. The 30 runs use leapfrog with a second-order start, zero boundary values and an intensity floor of $10^{-120}$. The default step is h/6. At v = 0.4 and κ = 4 the time-12 displacements at h = 1/2, 1/4 and 1/8 were 3.0455, 3.0402 and 3.0380. Halving the step at the finest grid changed the result by 0.00027. At time 36 on the middle grid, halving the step shifted X from 2.45928 to 2.45788. Extending the domain from ±28 to ±36 left those default-step digits unchanged. Reversing the launch reversed the displacement. The r = 0 pair at h = 1/4 and v = 0.4 reached 4.782 at time 12 with overlap one.

Across all runs, sampled relative energy drift remained below $10^{-4}$ and relative charge drift below $10^{-12}$. No sampled intensity exceeded 1.05. Charge and energy are unscaled lattice sums for one component, with the symmetric share of the coupling. These finite-duration tests do not establish a global energy lower bound, absence of blowup for other preparations or permanent binding.

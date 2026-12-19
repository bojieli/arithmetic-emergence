# Does a turning Gaussian clock measure integrated proper time?

Over six time units, the phase of a turning field packet fell 0.792% short of the prediction along its charge center. Along its intensity center the phase exceeded the prediction by 0.293%. Both effects survived refinement. Their opposite signs reflect how the center moves relative to the local phase flow. An extended, deformable field has more than one candidate clock trajectory.

## Model and launch

Use the round 33 orbital model. Fix one internal winding r and a stationary Gaussian along the commuting third spatial axis. On the remaining plane evolve

$$
u_{tt}=(D_x^2+D_y^2)u-(1+λ_r+α-α\log|u|^2)u,
\qquad D_j=\partial_j+iA_j .
$$

Here $α=0.1$, $B=πr/6$, $A=(0,Bx)$, $λ_r=4\sin^2(Bh^2/2)/h^4$ and h is spatial spacing. The internal circle has length 12 and pitch $h^2$. Define $β=(α+\sqrt{α^2+B^2})/2$ and $ω=\sqrt{1+λ_r+α+2β}$. Launch at speed parameter v with $γ=(1-v^2)^{-1/2}$ and

$$
u_0=\exp[-β(γ^2x^2+y^2)/2-iBxy/2-iγωvx],
\qquad \dot u_0=(βγ^2vx+iγω)u_0 .
$$

The v = 0 continuum solution rotates at ω. The transverse kick with v = 0.4 is an initial preparation. A fixed magnetic background does not possess the transverse boost symmetry that would guarantee an exact moving Gaussian.

Use centered differences and multiply every forward neighbor by the phase of the integrated connection on its edge. Use inverse phases backward, centered leapfrog with time step h/6 and a second-order startup. Set zero boundaries at ±16, reduced to ±12 for the finest runs after a box check. Floor squared amplitude at $10^{-120}$ inside the logarithm.

## Measuring a phase along a path

Track centroids of $\mathrm{Im}(\bar u\dot u)$ and $|u|^2$ separately. At each center interpolate the complex field using four points per spatial direction. For a gauge change $u'=e^{iχ}u$, $A'=A-\nabla χ$, transform nodal values to the original gauge before interpolation and transform the result back at the center. For each piecewise straight path compute

$$
Φ=Δ\arg u+\int A\cdot d\mathbf x,\qquad
τ=\sum_j\sqrt{Δt_j^2-|Δ\mathbf x_j|^2}.
$$

The first term unwraps consecutive phase differences. The connection integral is exact on each segment because A is linear. Compare Φ with $ω_{\mathrm{rest}}τ$, using the measured phase per unit time of a stationary packet on the same grid.

At h = 1/8, independently evolving the symmetric gauge with $χ=Bxy/2$ changed the raw charge-center phase from 8.64852 to 8.13712 radians. The connection integral changed from −0.88756 to −0.37616. Corrected phases agreed within $10^{-9}$ radians. Reversing winding also preserved the corrected result on the reflected path.

## Resolution and path dependence

These are phase differences $Φ-ω_{\mathrm{rest}}τ$ in radians. The neutral straight control uses r = 0. Both turning columns use r = 1.

| Spatial spacing | Straight charge center | Turning charge center | Turning intensity center |
|---|---:|---:|---:|
| 1/2 | −0.009917 | −0.080828 | +0.003391 |
| 1/4 | −0.002502 | −0.066596 | +0.018088 |
| 1/8 | −0.000627 | −0.062863 | +0.021993 |
| 1/16 | untested | −0.061914 | +0.022969 |

The straight control approaches zero at second order. The turning results approach distinct nonzero values. At the finest spacing the charge path gave τ = 5.52123 and Φ = 7.76009, while the intensity path gave τ = 5.52557 and Φ = 7.85114. The centers finished 0.141 apart. These trajectories require full spatial data.

At h = 1/8 halving the time step changed the calibrated charge-path residual by 0.000109 rad. Reducing the box to ±12 changed the corrected phase by less than $10^{-8}$ rad. At h = 1/16 decimating the path samples from 48 to 24 per unit time changed the analytic-rest residual by less than 0.000064 rad on either path. The maximum relative charge drift was below $8\times10^{-14}$.

## Why the residual changes sign

Write $u=R e^{iθ}$, $E=\partial_tθ$, $\mathbf k=\nabla θ+A$ and $μ=\sqrt{E^2-|\mathbf k|^2}$. Along a path of velocity V in the region where this phase gradient is future timelike,

$$
Φ-ωτ=\int(μ-ω)dτ+
\int\left[E+\mathbf k\cdot\mathbf V-μ\sqrt{1-|\mathbf V|^2}\right]dt .
$$

The first term measures local changes in the invariant phase rate. The second is nonnegative by the timelike inner-product inequality and vanishes when $\mathbf V=-\mathbf k/E$. The decomposition uses the analytic ω so the residual differs slightly from the rest-calibrated comparison.

At h = 1/16 the first term was −0.06298 rad along the charge path and −0.06485 along the intensity path. The velocity mismatch added 0.00166 and 0.08825 rad respectively. The larger mismatch reverses the sign. Estimates use interpolated centered covariant derivatives and midpoint averages. The difference between the directly measured residual and these two contributions fell from 0.00337 to 0.00086 rad along the charge path as spacing halved from 1/8 to 1/16. The finest intensity-path difference was 0.00070 rad.

The real part of the continuum wave equation gives $μ^2=1+λ_r+α-α\log R^2+(R_{tt}-\nabla^2R)/R$. Amplitude and its derivatives can both change the local rate. Adjusting ω only for the local amplitude increased the absolute charge-path discrepancy from 0.06218 to 0.06896 rad. Separating deformation from launch transients would require other preparations.

The discrepancy is resolved numerically for these field observables. It gives no universal acceleration correction to ideal clocks. The test assumes the special-relativistic proper-time functional, a prescribed magnetic connection and one finite-duration launch family.

Run python3 run.py with a C++17 compiler. The 20 cases in results.json list inverse spacing, winding, speed parameter, gauge flag, time subdivision and box half-width. A clean repeat reproduced the file byte for byte.

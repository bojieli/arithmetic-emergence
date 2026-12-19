# R1105 · Can the field that changes the speed obey the same metric law as matter?

**Within this particular scalar extension, a nonconstant signal speed is incompatible with one minimally coupled equation for every weak mode on arbitrary time-dependent vacuum backgrounds.** Angular matter alone can be made to obey a common metric equation. The obstruction is in treating the propagating magnitude itself as another minimally coupled massless probe. This condition is stronger than sharing a cone. It is not a requirement that general relativity places on its gravitational perturbations.

## What was changed

[R491](../../round491/metric/report.md) tested unit time inertia and a common amplitude-dependent stiffness. Allow arbitrary smooth positive time inertia for the radial field on an interval, and change coordinate to its canonical variable r by integrating the square root of inertia. Assume the angular coordinates n have no kinetic mixing with r, both share speed f(r)>0, and the angular vacuum is independent of r with zero potential along the entire vacuum branch. Work locally away from singular values. The radial action and equation on this branch are

    2L = r_t² − f(r)² |∇r|²
    r_tt = f ΔF,    F′=f.

Choose any lapse N(r)>0. The isotropic candidate line element is −N² dt² + (N/f)² dx². To make angular matter obey this metric exactly, assign its squared time derivative, squared spatial gradient and potential the three weights N²/f³, N²/f and N⁴/f³. This is just the metric volume element times its inverse metric for the derivative terms. It is an additional law, compatible with an angular potential inherited from the graph. It does not explain the preferred frame, the choice of f or the lapse. At an angular vacuum the radial speed and the angular speed coincide.

## A local obstruction

Vary r by χ. Differentiating the radial equation gives

    χ_tt = f′ χ ΔF + f Δ(fχ).

To compare with the minimally coupled scalar in the same metric, first derivatives fix the local rescaling y=wχ, w=f^(3/2)/N up to a constant. The putative equation is

    ∂t(w⁻² y_t) − div(f² w⁻² ∇y) = 0.

Pick smooth initial data with r_t=0 and ∇r=0 at one point. At that point r_tt=f²Δr. Multiply the proposed equation by w. The two terms from w′ times r_tt and f²Δr cancel exactly, independently of N. The remaining residual is

    χ_tt − f² Δχ = 2 f f′ χ Δr.

Local spatial curvature Δr is free in the initial data. Requiring the identity on all such backgrounds forces f′=0 throughout the interval. With f constant a rolling homogeneous solution forces (1/w)″=0, or N affine in r. Conversely that affine choice works on every free radial background. Thus the only exact family here is conformal to a fixed flat metric, with unbent geometric-optics rays. Derivative-dependent redefinitions, extra modes, nonminimal curvature couplings and a distinct law for gravity itself remain outside this test.

## Numerical check

[test.py](test.py) differentiates a conservative spatial discretization of the radial equation using Richardson extrapolation. It evaluates the independent metric operator on r=1.08−.08 cos x with r_t=.09 sin x and a nonconstant probe. At x=0, f=rᵖ and N=rᑫ predict a residual .16p. For p=2, q=1, the 64 to 512 point results go from .319868 to .319998. Changing q to 3 gives .319997 at 512. For p=−1, q=.5 the sign reverses and the measurement is −.159997. The canonical p=0, q=1 residual at the test point is below 10⁻⁷. All results (`test.log`) also give maximum errors against the full residual across the whole profile.

[control.py](control.py) reproduces the p=2, q=1 static vacuum match and the homogeneous rolling discrepancy from R491. Refinement reduces the former from .000406 to .00000635 and the latter approaches −.24. For angular matter with the newly assigned metric weights, a five-cycle quartic perturbation instead converges to the prescribed massive metric operator on a dynamic background, with residual falling from 2.20×10⁻⁵ to 3.44×10⁻⁷. Controls (`control.log`). This checks a local equation, not long-time nonlinear evolution.

Reproduce from this folder with the R408 Python environment and NumPy. The [protocol](protocol.md) and two scripts require no remote data.

[Independent audit](../../round1111/audit/report.md) gives explicit power laws with an added curvature coupling that evade the minimal-coupling obstruction.

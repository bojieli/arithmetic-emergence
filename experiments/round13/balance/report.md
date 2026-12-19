# Do static energy accounting, light bending and orbital precession agree?

This is a consistency check of a scalar family. It is separate from the Schrödinger lattice. Use the round 8 weight experiment's static source energy, with matter at rest coupling through $N=e^{-g}$ and field gradient energy weighted by $N^a$. For exterior probes allow a spatial metric factor $A=e^{bg}$. We assume a prescribed static source with no further spatial stresses or dependence on A. In particular the earlier active-mass identity is conditional on this source law. Introducing a fully metric-dependent source could change that identity.

Set gravitational length and c to one. In spherical vacuum the field variable $y=2(1-e^{-ag/2})/a$ is harmonic. Write $q=1/r=y$ with r isotropic. Thus $g=-2\log(1-aq/2)/a$, with limit g = q. To leading order the optical index is $1+(1+b)q$. Its excess relative to the general-relativistic excess is $(1+b)/2$. Circular motion fixes the mass normalization.

For a nearly circular timelike geodesic let $z=q/(1-aq/2)$ and $J=L^2/(Ar)^2$. The radial mass-shell equation gives $J=z/[1-(1+b)z]$ on a circle. At fixed energy and angular momentum the radial kinetic term at log-radius displacement t is
$$
R(t)=(1+J)[N(r)/N(re^t)]^2-1-J e^{-2t}[A(r)/A(re^t)]^2 .
$$
The squared ratio of small radial to azimuthal frequency is $-R''(0)/(2J)$. Equivalently it is $[1-(1+b)z]$ times the log derivative of circular $L^2$ with respect to r. The code compares both forms, one through finite differences. Expanding the ratio gives precession $2\pi(1+2b+a/4)q+O(q^2)$. Schwarzschild gives $6\pi q$ at this order.

Matching the total static Hamiltonian to active mass for nonzero field energy selects a = 1 in the round 8 source family. Matching leading bending selects b = 1. Together these predict 13/12 of the Schwarzschild precession, confirmed by 1.083385 at q = 0.00001. With a = 1, fixing precession instead selects b = 7/8, giving 15/16 of the required bending. This is a failure of simultaneous matching within specified assumptions. It does not exclude more general scalar theories or alternative source laws.

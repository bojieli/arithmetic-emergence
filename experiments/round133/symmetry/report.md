# Can the arithmetic graph generate a gravitational wave by changing its edge lengths?

**Moving the existing nodes in flat spacetime gives zero linearized curvature. Independent edge and face measurements can describe a curved metric, but reproducing the two gravitational wave polarizations requires new physical degrees of freedom in this linear model.** The distinction matters even if a proposed extension has exactly the same wave speeds as the original scalar.

## What can a change of coordinates produce?

The graph has three spatial directions and a cyclic counter. A positive Y step at X=x adds qx to the counter. A step in X followed by Y can therefore land on a different counter value from the opposite order. We tested both orders, including the longer fifth steps in the wave operator.

Suppose each node is displaced in a flat four-dimensional embedding. Compute the changes of the squared intervals along each edge and across each elementary face. After averaging over the counter, these first-order changes give a metric perturbation

    hμν = Dμ ξν + Dν ξμ,

where D denotes a lattice difference. This is a coordinate transformation. Commuting visible differences give zero linearized curvature. The result holds for arbitrary node displacements and arbitrary mixtures of counter harmonics at first order.

We evaluated 3,096,000 elementary X,Y loops on explicit five- and 25-counter graphs. The two path orders gave differences up to 3.80 before counter averaging. After averaging the largest difference was below 2.50 × 10⁻¹⁵. The largest remaining curvature diagnostic was 3.06 × 10⁻¹³. An independent shear of unit amplitude gave .585786. The graph's counter rotation and the curvature of the visible metric are distinct observables.

## Why are the original lengths insufficient?

For a wave traveling along W, the two transverse traceless polarizations are the difference hXX−hYY and the shear hXY. Under reflection of X the first is even and the second is odd. Independent scalar lengths along X, Y and W supply the first pattern. Even a second set of lengths on the fifth links still lacks the second. A difference of face diagonals supplies the missing shear.

A counter-independent scalar perturbation alone supplies neither pattern at linear order if the measurement respects the graph symmetries. More generally, a simple scalar pole has one independent amplitude at fixed positive frequency. Local linear measurements of that amplitude cannot produce a pole of rank two.

## What has to be added?

Four independent squared intervals along the coordinate axes and six independent intervals across two-axis faces suffice to encode a general symmetric spacetime metric. The mixed intervals require new information about angles. A sum of the lengths of the two traversed edges cannot provide it. The exact map uses a choice of orientation. Centering the measurements symmetrically instead loses some information at the shortest lattice wavelength.

We tested several dynamical laws for these independent variables on 33 axial, oblique and short-wavelength cases.

* Six unconstrained spatial strains carry six wave amplitudes.
* Removing spatial coordinate shifts leaves three, including a transverse scalar.
* Removing a trace degree of freedom as well leaves two. For a local example, the response strength near the wave pole still differs from the target by a factor proportional to the inverse fourth power of spatial wave number.
* The [R130 tensor equation](../../round130/constraint/report.md) expressed in the ten interval variables gives two propagating modes and the expected response to a static energy source at nonzero momentum. Four temporal components have no independent second time derivatives. They implement the lapse and shift sector of the added law.

A separate derivative coupling restored the target response for an already transverse traceless source in the spatial-only model. It still could not accept generic traceful stress or a static energy density. Counting polarizations alone would miss these failures.

## Scope

The obstruction concerns finite-range linear response near the symmetric background, with the stated observable and gauge assumptions. It does not exclude new collective modes from interacting matter or a different background. Giving the graph independent intervals and a tensor action is a consistent linear extension. The graph's original scalar dynamics have not derived those intervals or that action.

[Derivations, controls and replay](methods.md) · [Initial plan](protocol.md) · [Derivative control](derivative.md)

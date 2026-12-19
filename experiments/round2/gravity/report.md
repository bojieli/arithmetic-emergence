# Radar test of intrinsic optical curvature

**Question.** Can propagation times distinguish the Euclidean plane from known curved optical geometries, and can a non-geometric delay fool that inference? These synthetic controls validate an observer under stated assumptions. No curvature response law is derived from the Heisenberg group.

## Geometry from signals

Assume a static isotropic optical metric of constant Gaussian curvature, with reciprocal minimum-time rays and clocks calibrated to common time units. One central transceiver and eight surrounding transceivers are arranged on an equal-travel-time circle. The decoder knows that adjacent rays occur in cyclic order, that each intervening angle is less than π and that the ring wraps once. It does not receive angles, positions, true radius, slowdown or curvature. At each link a one-round-trip burst and a two-round-trip burst return elapsed times

$$T_j=b+2j d+e_j,\qquad j=1,2.$$

Here d is optical distance, b is a fixed per-burst startup delay, and errors are independent Gaussian draws per timing. Each pair uses its own elapsed-time clock, so clock origins need no synchronization. Clock rates must agree. Estimate d by $(T_2-T_1)/2$. Denote the mean radial estimate by R and the adjacent distances by $l_i$.

Write $S_K(r)=\sin(\sqrt K r)/\sqrt K$ for positive K, $S_0(r)=r$, and use hyperbolic sine with $\sqrt{-K}$ for negative K. Bisecting the isosceles geodesic triangles gives the closure equation

$$\sum_{i=1}^8 2\arcsin\left(\frac{S_K(l_i/2)}{S_K(R)}\right)=2π.$$

For example on a unit sphere, the dot product is $\cos l=\cos^2 R+\sin^2 R\cos θ$, giving the ratio directly. The hyperboloid analog follows from $\cosh l=\cosh^2 R-\sinh^2 R\cos θ$. At fixed $0<l_i/2<R$ the ratio increases strictly with K in the tested range. This follows by differentiating the log ratio and using monotonic decrease of $x\cot x$ and increase of $x\coth x$ for positive x below π/2. The decoder bisects $KR^2$ in [−2,1.4], rejecting absent roots. All simulated trials admitted a root.

## Independent forward model and controls

Run `python3 run.py` in this directory. The standard-library program generates eight irregular angular gaps by normalizing independent uniform weights in [0.7,1.3]. It uses ambient Cartesian distances on the plane and dot products on embedded unit spheres and hyperboloids. Seeded probes 94506–94633 are paired across 36 conditions, 128 per condition. The inverse receives timing arrays only. All noiseless corrected runs recovered optical K to absolute error below $10^{-9}$.

|True K|Mean and SD at radius 0.5, noise SD 0.002|Mean with startup 0.04, uncorrected|After correction, noiseless|
|---:|---:|---:|---:|
|−1|−0.99714 ± 0.05289|−1.19938|−1|
|0|0.00239 ± 0.05010|−0.30805|0|
|+1|1.00193 ± 0.04763|0.58271|+1|

The uncorrected control takes $T_1/2$ as distance. Doubling all travel times keeps flat curvature zero and changes ±1 to ±0.25, as required by the inverse-square length units of curvature. Differencing cannot remove delays proportional to path length or errors that vary between bursts. At timing noise 0.002 and radius 0.25 only 194/384 trials met an exploratory absolute-error tolerance of 0.25, compared with 384/384 each at radii 0.5 and 0.8. Small circles become difficult because the curvature correction to a chord begins at order $KR^3$. Bigger circles improve sensitivity only while the constant-curvature assumption remains valid.

## Identifiability limit

In a static spacetime $ds^2=-N^2dt^2+h_{ij}dx^i dx^j$, the null condition gives $dt^2=(h_{ij}/N^2)dx^i dx^j$. The calibrated travel-time experiment recovers the **optical** metric. Even perfect measurements with this model cannot separate lapse N from spatial geometry h.

For an explicit counterexample on a bounded patch choose $g=Ω^2(-dt^2+dx^2+dy^2)$, $Ω=(1+K(x^2+y^2)/4)^{-1}$ with positive denominator. Its optical metric is Euclidean for every K. Spatial slices have Gaussian curvature $-Ω^{-2}Δ\log Ω=K$, by direct differentiation. All null travel times using the same coordinate clock and instantaneous reflection, including round trips measured at the center where Ω=1, coincide. Local proper clock rates away from the center can distinguish these cases if independently compared. Thus one cannot identify gravitational spacetime curvature from null path order alone. Varying refractive index in a flat background can also produce genuinely curved optical geometry. Future tests need independent clocks, freely falling probes and a specified source-to-geometry dynamics.

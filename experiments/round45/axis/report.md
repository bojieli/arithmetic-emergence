# Why axial clock agreement cannot select three large dimensions

On a line with any finite transverse graph, one common axial wave operator gives an exact Lorentz transformation of the continuum solutions. We repeated the moving clock test on a seven-site path, a five-site cycle, a five-site star and a fully connected graph on five sites. Each product with an infinite line has only **one** large-scale direction. All four reproduced the predicted slowing as the axial and time grids were refined. The transverse graph affects the rest signal, but the axial transformation applies to every one of them.

## Statement and proof

Let G be any fixed finite graph and let $u(w,t)$ take a real vector of values indexed by G at each point of the continuous axial line. Consider
$$
u_{tt}-u_{ww}=F(u),
$$
where F is the same function of that vector at every w and t. For example take the positive graph Laplacian $L_G$ and componentwise functions
$$
F(u)=-L_G u-u+a u\log u^2,\qquad a=0.1.
$$
Define the logarithmic product to be zero at zero. The argument allows arbitrary fixed transverse couplings that enter through F. It assumes one axial speed, scaled to one, and no additional derivative terms distinguishing the time and axial coordinates.

For any twice differentiable solution U, set $W=\gamma(w-vt)$ and $T=\gamma(t-vw)$, with $|v|<1$ and $\gamma=1/\sqrt{1-v^2}$. The field $u(w,t)=U(W,T)$ is a solution wherever U is defined. By the chain rule,
$$
\partial_t^2-\partial_w^2=\gamma^2(1-v^2)(\partial_T^2-\partial_W^2).
$$
The right-hand side of the field equation simply evaluates F on the transformed values. At $w=vt$, every fixed scalar readout of the vector returns exactly its rest history at $T=t/\gamma$. Any matched sequence of transverse zero crossings is therefore dilated by γ even when the intrinsic oscillator is anharmonic. This assumes the crossing features are well defined and observed at the corresponding center. A time derivative at fixed laboratory w can change under the boost. We use only field values in the two phase detectors.

This proof uses neither the number of vertices nor the multiplication rule nor even local regularity of the graph. For any connected finite G of diameter D, the product graph with the integer line has word-ball counts between $|G|(2(r-D)+1)$ and $|G|(2r+1)$ for $r\ge D$. Hence its large-distance growth exponent is one. If other directions are extended separately the same boost can still act on the distinguished axis. Thus axial rate agreement does not identify how many independent directions are large, or whether transverse motion shares this symmetry.

## A nonlinear packet for every graph

For the displayed logarithmic example an exact rest family in the continuum is
$$
U_i(W,T)=e^{-a W^2/2}y_i(T),\qquad
y''=-L_G y-(1+a)y+a y\log y^2.
$$
The axial Gaussian produces the potential $a^2W^2-a$ on differentiation. Its $W^2$ term cancels the corresponding logarithm exactly. The substitution works at a zero component by continuity. This gives explicit localized solutions on any interval of existence of the finite oscillator system. We make no assumption that a generic pulse forms such a shape, remains close after perturbations or represents a fundamental particle.

The numerics use $\log\max(u^2,10^{-100})$ to avoid singular floating-point evaluations. The boost proof applies also to this altered force, while exact Gaussian separation applies to the unfloored law. At field levels below $10^{-50}$ the change of the local force is bounded by $2a\,10^{-50}/e$ in absolute units. This pointwise bound does not estimate the finite-time trajectory error.

## Independent graph experiments

Use unweighted edges. Set $y_i(0)=1+0.03b_i$ and $y_i'(0)=0$ for the following zero-mean contrast vectors, indexed from i = 0.

* On the seven-site path, $b_i=\cos[\pi(i+1/2)/7]$.
* On the five-site cycle, $b_i=\cos(2\pi i/5)$.
* On the star and complete graphs, $b=(1,-1/4,-1/4,-1/4,-1/4)$. Vertex zero is the hub of the star.

The rest history is even in T. Integrate the finite oscillator system using classical fourth-order Runge–Kutta at spacing 1/4096, then interpolate it to initialize the boosted field at t = 0 and one tick earlier. Cut the Gaussian tail for $|W|>42$. Start independent stationary and moving runs with launch speeds 0 and 0.6. Thereafter integrate the full vector field with all transverse links and nonlinear forces, with no profile constraint or prescribed trajectory. Use periodic axial length 192, spacings $h=1,1/2,1/4,1/8,1/16$ and time steps $0.2h$. Both differences are centered, as in round44/axial. The elapsed time is 50. The exact boost theorem refers to the infinite line. The periodic simulations approximate it over this interval.

At every tick, estimate the center by the first moment of energy on the axial interval [−96,96). The energy weight sums the squared centered time derivative, the local potential $(1.1-a\log u^2)u^2$ and half the squared differences to each neighbor with axial coefficient $1/h^2$. Fit center versus time by least squares to measure speed. In the continuum on the line a symmetric localized rest solution has zero net axial momentum. Conservation of axial energy and momentum implies uniform center-of-energy motion under a boost. The simulation uses the measured center rather than feeding the speed to the detector.

Cubic interpolation at that center gives two traces, the vertex mean and the projection on b divided by its squared norm. Find positive-to-negative zero crossings by linear time interpolation. Regress the rest crossing times on the moving crossing times, using the same indices in both records and an intercept. This estimates the normalized rate without supplying the boost factor. Use the slope of rest times against cycle index to report effective angular rest rates. The matched procedure discards any excess crossings in the longer record. Missing or duplicated features would spoil this correspondence. A separate comparison uses the full stationary and moving windows independently.

## Results

At the finest grid the measured speeds lie between 0.599695 and 0.599697. Their predicted rate fractions are about 0.80023. The prescribed continuum speed 0.6 gives 0.8 exactly.

* The path carrier gives 0.800171 and its contrast 0.800171. Their respective rest rates are 1.06672 and 1.06591 radians per unit time. These signals have nearly equal frequencies and give little independent discrimination.
* The cycle carrier gives 0.800170 and its contrast 0.800126. The corresponding rest rates are 1.06672 and 1.55465.
* Both the star and the complete graph give 0.800173 and 0.799988 for rest rates 1.06673 and 2.45639. Different intrinsic rates therefore coexist with common axial slowing.

The worst absolute discrepancy from the rate predicted by the measured speed over both readouts and all four primary graphs fell from 0.02803 through 0.01661, 0.004026 and 0.000967 to 0.0002403. The contrast records have 7, 10 and 16 matched crossings for path, cycle and star respectively. Using whole-window calibrations instead changes the finest contrast ratios by up to 0.000095. The largest sampled fractional energy drift among the finest primary moving cases is below 0.000043. Doubling the rest-history resolution for the cycle changes either normalized rate by less than $5\times10^{-11}$. These are finite numerical checks. The exact result derives from covariance of the continuum equation. It does not assert convergence for arbitrary nonsmooth discrete preparations.

## Equal rest calibrations can hide different graphs

On the star, the four outer vertices start with equal values and velocities. They continue identically because each has the same neighbor dependence. Adding every edge among those four values changes no force on that invariant subspace. Thus the star and complete graph give identical entire histories, including rest calibration and axial motion, even at finite resolution. We checked equality of all saved detector samples, energies and centers on all five grids. The program asserts this before saving the summary.

To leave this subspace, add 0.5 to the second component of b and subtract 0.5 from the third, preserving its mean. On the grid with h = 1/8, the largest absolute difference of the two moving contrast records is then 0.01705. Their normalized rates remain close at 0.79992 and 0.79995. The full transverse histories distinguish these graphs under a more informative preparation. Their common axial transformation persists.

Run python3 run.py with clock.cpp and a C++17 compiler. Results include the matched and unmatched rates, crossing times, energy checks and control runs. A clean repeat reproduced results.json byte for byte.

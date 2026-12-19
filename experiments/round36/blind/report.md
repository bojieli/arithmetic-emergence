# Can intensity and charge reveal the signed arithmetic field?

**Yes for the moving Gaussian family tested here.** Two different initial curvatures separate the field from the shear already present in the launch. A receiver using intensity and signed charge recovered all 66 randomized test labels without access to energy, momentum, spatial phases or gauge links. Removing the sign of charge creates an exact ambiguity when either direction of internal rotation is allowed.

## What the observer measures

The graph adds x to its central counter on each positive Y step. In a single harmonic r of period $12/h^2$, the Y link carries phase $Bhx$ for physical coordinate x and lattice spacing h, where $B=\pi r/6$. The aim is to recover the signed field, including a control with the link switched off. Winding number inference then uses this known conversion and the label range $-5,\ldots,5$.

The receiver gets two calibrated images or their moments. From intensity $I=|\phi|^2$ it uses the center $(X_I,Y_I)$, initial variances $V_x,V_y$ and total S at launch. From signed charge density $\rho=\mathrm{Im}(\bar\phi\phi_t)$ it uses the center $(X_Q,Y_Q)$ and initial total Q. Time and space scales, the direction of the launch axis and orientation of the transverse axis are known. The images must share a calibrated normalization for $Q/S$. Signed charge is a separate sensor assumption. The generator uses the links to simulate the dynamics, while the inference function receives only the moments and spacing. The [earlier energy-based estimator](../../round35/inverse/report.md) uses a different conservation law and a six-unit record.

## Why two curvatures suffice

Write the transverse continuum equation as
$$
\phi_{tt}=[\partial_x^2+(\partial_y+iBx)^2]\phi-F(I)\phi
$$
with real onsite coefficient F. In this gauge suppose the launch has
$$
\phi=A\exp[-(\beta x^2+b y^2)/2-i(qx+\sigma xy)],
\qquad \phi_t=(\beta u x+i\Omega)\phi.
$$
The amplitudes, widths, shear $\sigma$, frequencies and drift are unknown. At launch $\Omega=Q/S$, $V_x=1/(2\beta)$ and $V_y=1/(2b)$. Let $v=\dot X_Q$. Continuum charge continuity gives $v=q/\Omega$. The longitudinal and transverse charge fluxes at launch are $(q+\sigma y)I$ and $-(B-\sigma)xI$. The spatially uniform initial temporal phase rate has zero gradient. Differentiating integrated transverse flux therefore gives
$$
\dot X_I=u,\qquad
\ddot Y_Q=-(B-\sigma)u/\Omega .
$$
In $I_{tt}=2|\phi_t|^2+2\mathrm{Re}(\bar\phi\phi_{tt})$ the only term odd in y is $-4q\sigma yI$. Consequently
$$
\ddot Y_I=-4q\sigma V_y,\qquad
\widehat B=-\frac{\Omega\ddot Y_Q}{\dot X_I}
-\frac{\ddot Y_I}{4\Omega \dot X_Q V_y}.
$$
The first term measures the difference between field and shear. The second estimates shear independently. Neither the spring constant nor the logarithmic force enters these launch identities. They do require the specified spatial structure of the state and its initial time derivative.

## The lattice correction

The simulation uses centered nearest-neighbor second differences, Y links $\exp(iBhx)$, and a leapfrog time step $h/8$. For Gaussian profiles the expectation of a transverse link includes a neighbor overlap and an average phase. Put $\lambda=B-\sigma$. Replacing well-resolved Gaussian sums by integrals gives
$$
-\Omega\ddot Y_Q/\dot X_I
=\lambda\exp[-h^2(1/(8V_y)+\lambda^2 V_x/2)].
$$
The spatial overlap in the longitudinal current also multiplies the intensity curvature. Explicitly, writing $D_x=\exp[-h^2(1/(8V_x)+\sigma^2V_y/2)]$, the launch values are $\dot X_Q=D_x\sin(qh)/(h\Omega)$ and $\ddot Y_I=-4\sigma V_y D_x\sin(qh)/h$. Their ratio still yields $\sigma$. These are spatial discretization formulas in continuous time. Finite sampling and time integration supply further errors.

Use 20 fixed-point iterations for $\lambda$ on the low branch $|\lambda|h\sqrt{V_x}<1$, starting from the uncorrected value. Abstain on leaving that branch or if either fitted longitudinal speed is smaller than 0.02 in magnitude. The nonlinear inversion has another branch at high spatial frequencies. Nothing in the receiver resolves that alias without the launch-range assumption.

The launch symmetry under time reversal, x reflection and complex conjugation makes the x centers odd in time and the y centers even. Fit the first quarter time unit by least squares with powers 1 and 3 for x and 0, 2 and 4 for y. Use the first two derivatives at zero and round $6\widehat B/\pi$. This window was selected after testing several settings on the initial launches, then held fixed for randomized tests.

## What passed and what failed

The onsite coefficient is $F=1+C+0.1-0.1\log I$, with a numerical floor at $10^{-150}$ inside the logarithm. For the original launch, $C=[2h^{-2}\sin(\pi r h^2/12)]^2$, $b=(0.1+\sqrt{0.1^2+B^2})/2$, $\sigma=B/2$, $A=1$ and velocity parameter 0.4. All 11 labels passed at each spacing $1/2,1/4,1/8$. Worst absolute errors in label units were 0.0330, 0.00938 and 0.000526 or less.

A stronger control keeps $C=0.8$ and $b=0.65$ for every label. Use both amplitudes 0.5 and 1.5, velocities −0.5 and 0.25, and shear either zero or 0.43. The latter uses an intensity drift 80% of the velocity parameter. All 88 launches at $h=1/4$ passed. Dropping the lattice correction left 72 correct. Inferring the field from charge curvature alone by imposing $\sigma=B/2$ gave eight correct. With the actual field switched off while retaining signed shear from four nonzero nominal fields, the full receiver recovered zero four times. The charge-only rule missed all four.

For the 66 fresh tests at $h=1/8$, sample both signs of rotation and velocity, amplitudes from 0.5 to 1.8, speed magnitudes 0.20 to 0.60, b from 0.45 to 0.95, shear from −0.8 to 0.8 and drift multipliers from 0.7 to 1.2. Keep $C=0.8$ independent of label. In all suites the generator takes $\beta=b/(1-v_0^2)$, $q=\Omega v_0$ and $\Omega^2=(1+C+2b+0.1-0.1\log A^2)/(1-v_0^2)$ with velocity parameter $v_0$. Six draws per label all passed, with worst error 0.375. On a separate label-five launch at $h=1/8$, halving the time step changed the estimate from 4.98729 to 4.98827.

## Precision and non-identifiability

Add independent Gaussian errors to each centroid coordinate and sample. The code draws the equivalent Gaussian error on each fitted derivative using the norm of its linear weights. With 100 repeats per fresh launch and exact initial calibration, coordinate noise of standard deviation $10^{-4}$ gave 6,578 correct out of 6,600. At $10^{-3}$ the same receiver gave only 2,551. Increasing the window to 0.75 and using two additional polynomial powers in maximum degree gave 6,073 at that noise level, but only 62 of 66 clean. At centroid noise $10^{-5}$ with independent 1% relative errors in $Q/S,V_x,V_y$, the quarter-unit receiver got 6,586 of 6,600. This tests moment errors directly, without a detector or image reconstruction model.

Finally, $(\phi,B)\mapsto(\bar\phi,-B)$ preserves the field equation with unchanged C. It preserves every intensity sample and negates the entire charge image. Normalized charge centers remain the same. Our two conjugate runs gave exactly identical recorded moments after compensating the sign of Q. No receiver restricted to intensity and normalized charge centers can distinguish that pair. Access to signed charge removes this particular ambiguity. Both centered stationary controls triggered abstention. The experiment establishes a local inference rule for a restricted moving family and leaves arbitrary initial fields unresolved.

Run `python3 run.py` with a C++17 compiler. Each data row in `results.json` lists time, two intensity-center coordinates, two charge-center coordinates, S, Q and both raw intensity second moments. Initial centers vanish by construction. A clean-directory repeat reproduced the file byte for byte.

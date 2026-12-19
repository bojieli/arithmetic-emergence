# Does the internal frequency of a pair determine its free fall?

Four packets with different internal labels have the same point-particle trajectory when a common metric governs their entire wave equation. Changing only the internal stiffness instead produces four different trajectories. Both models agree exactly in the reference region. A flat-space dispersion measurement alone cannot decide which coupling is present.

## What is assumed

Use an effective, dimensionless, one-dimensional pair mode with $q=2\pi r/12$, $m^2=1+q^2$ and frequency squared $m^2+k^2$ in the reference region. Test $r=0,1,2,6$. We take this particular quadratic spectrum as input. For example the earlier contact-pair model with splitting $1-\cos(2\pi r/12)$ has a different spectrum. We do not propagate the microscopic constituents here.

Compare two extensions to a static environment with strength $V(x)>0$. Write the complex scalar wave equation as
$$
u_{tt}=N\partial_x(N\partial_xu)-N^2M^2u.
$$
The common-lapse model has $N=V$, $M=m$ and spatial line element dx. This is the scalar equation of the prescribed metric $ds^2=-V^2dt^2+dx^2$. The internal-only model has $N=1$, $M^2=1+q^2V^2$. The latter changes the stiffness of the internal component only. No source equation for V is supplied. The first model has universal metric coupling by construction.

## Clock and fall predictions

At constant V the frequency is $\omega=N\sqrt{M^2+k^2}$. The ratio of a rest frequency to its reference value is V under the common lapse. The internal-only ratio is $\sqrt{(1+q^2V^2)/(1+q^2)}$. At $V=0.92$ this yields 1, 0.98334, 0.95899 and 0.92765 for increasing r. The corresponding common prediction is 0.92 for every mode. We measured the ratios by timing downward zero crossings of discrete wave modes on two constant backgrounds. These are static clock comparisons using a common coordinate time. Propagation and readout of exchanged light signals between two clocks are not included.

A ray with Hamiltonian $\omega(x,k)$ launched at rest has
$$
\ddot x(0)=-N^2\partial_x\log(NM).
$$
This follows by differentiating $\dot x=\partial_k\omega$ and using $\dot k=-\partial_x\omega$. At $V(0)=1$, $V'(0)=a$, the acceleration is $-a$ for every common-lapse mode and $-a q^2/(1+q^2)$ for internal-only coupling. In either model the local gradient of the rest-frequency ratio predicts the launch response.

For $V=1+ax$ with $a=0.004$, the closed-form release trajectories are
$$
x_{\mathrm{common}}(t)=[1/\cosh(at)-1]/a,\qquad
x_{\mathrm{internal}}(t)=[\cos(qat/m)-1]/a.
$$
The linear-lapse metric is flat. This first experiment concerns an accelerated coordinate system. We repeat the test with $V=1+ax+10^{-5}x^2$, whose common-lapse metric has nonzero curvature. For the common Hamiltonian the normalized momentum $p=k/m$ obeys $\dot x=V p/\sqrt{1+p^2}$ and $\dot p=-V'\sqrt{1+p^2}$. For the internal Hamiltonian, conservation of launch energy m gives $\dot x=p$, $\dot p=-(q/m)^2VV'$. Fourth-order integration of these ray systems also reproduces both linear-profile answers to within $10^{-10}$.

## Wave test

For each mode take real initial $u=\sqrt{m/M(x)}\exp[-x^2/(4\sigma^2)]$ and $u_t=-iNM u$. The conserved charge density $Q=-\mathrm{Im}(\bar u u_t)/N$ starts with the same normalized Gaussian profile for all preparations and zero spatial current. Propagate the full wave equation using the centered divergence form with arithmetic edge means of N, leapfrog time stepping and a Taylor second-order first step. Charge need not be positive for general waves. The endpoint negative fractions here were below $10^{-12}$. The centroid is the first moment of Q divided by total charge.

For this preparation the continuity equation $\partial_tQ+\partial_x[N\,\mathrm{Im}(\bar u u_x)]=0$ immediately gives an exact initial centroid acceleration equal to the charge-weighted mean of $-N^2\partial_x\log(NM)$ when boundary terms vanish. At later times the spread of wavenumbers and variations across the packet matter.

After 64 time units at width 8 and spatial step 1/32, displacements toward decreasing x under the linear common lapse were 7.9155, 7.9280, 7.9461 and 7.9695. The point prediction is 7.9741. With internal-only coupling the corresponding displacements were 0, 1.7545, 4.2627 and 7.4039 against 0, 1.7606, 4.2725 and 7.4015 for point rays. The neutral sector cannot see the background in this second model.

With the curved profile the common displacements were 7.8829, 7.8948, 7.9118 and 7.9339 against 7.9246. The internal-only values were 0, 1.7539, 4.2474 and 7.3477. Thus the distinction persists when the common metric has curvature.

A narrow spatial preparation samples a broader range of momenta. At width 1 and step 1/16 the linear-profile common displacements ranged from 5.5335 to 7.6450. Interpreting all wave centers as identical point probes would give an apparent violation even with a universal metric. A reliable comparison requires widths large relative to $1/m$ and small relative to the background variation scale. The launch does not project exactly onto the positive-frequency sector.

## Checks

Run python3 run.py with a C++17 compiler. There are 112 packet runs and 96 frequency comparisons. Default boundaries are at ±160 with zero field there and time step one quarter the spatial spacing. Increasing the half-length to 200 at spacing 1/16 in the linear profile changed final centroids by less than $10^{-10}$. The largest absolute relative charge change was below $10^{-11}$. With V fixed at one all packet centers stayed within $10^{-11}$ of zero. For width 8, the ratio of successive nonzero centroid differences at steps 1/8, 1/16 and 1/32 was between 3.9 and 4.1 in both profiles. Frequency comparisons at k equal to 0, 1 and 3 reached maximum absolute ratio error $1.69\times10^{-5}$ on the finest mesh. Repeated runs reproduced results.json byte-for-byte.

# A moving clock with zero topological charge

A sine-Gordon breather crosses the prescribed lapse well while continuing to oscillate. With $\omega=0.8$ and $\ell=1/8$ its internal phase gives 38.04736 cycles, compared with 38.04881 for a point clock. At $\ell=1$ the internal clock reads about 0.4005 time units more than proper time along the measured energy centroid. A trajectory test alone would miss this discrepancy.

## Preparation and predictions

Take $ds^2=-N(x)^2dt^2+dx^2$, $N=1-0.25\operatorname{sech}^2(x/6)$ and
$$
u_{tt}=N\partial_x(Nu_x)-N^2\ell^{-2}\sin u.
$$
For nominal launch $x_0=-12$, local speed $v=0.4$, $\gamma=(1-v^2)^{-1/2}$, set $\eta=\sqrt{1-\omega^2}$, $d=\gamma(x-x_0)/\ell$, $s=\eta d$, $p=-\omega v d$ and $y=(\eta/\omega)\sin p/\cosh s$. The initial data are
$$
u=4\arctan y,\qquad
u_t=\frac{4N(x)\gamma\eta}{\ell(1+y^2)\cosh s}
\left[\cos p+\frac{\eta v}{\omega}\sin p\tanh s\right].
$$
Both asymptotic vacua are zero. In flat space these data come from replacing $s,p$ by $\eta\gamma(x-x_0-vt)/\ell,\omega\gamma(t-v(x-x_0))/\ell$ in the field formula. Direct substitution uses $\eta^2+\omega^2=1$. In the rest frame at zero phase all energy is kinetic, giving rest energy $16\eta$ with action normalization $\ell$. The static lapse enters the initial velocity pointwise. This preparation is an approximation for a curved metric.

The timelike geodesic has specific energy $e=N(x_0)\gamma$. Integrating $dt/dx=1/[N\sqrt{1-(N/e)^2}]$ and $d\tau/dt=N^2/e$ to $x=12$ predicts $T=50.439168884$ and $\tau=37.35433492$. The point-clock cycle count is $\omega\tau/(2\pi\ell)$, and the point energy is $16\eta e$.

## Independent readout

Use the Killing energy density $\rho=\ell[u_t^2/(2N)+Nu_x^2/2+N(1-\cos u)/\ell^2]$. Track $X=\int x\rho\,dx/E$ with $E=\int\rho\,dx$. Since $\partial_t\rho=\ell\partial_x(Nu_tu_x)$, zero boundary flux gives $\dot X=-\ell\int Nu_tu_x\,dx/E$. Define $V=\dot X/N(X)$, $\Gamma=(1-V^2)^{-1/2}$. Arrival is the first crossing of $X=12$. The initial energy centroid differs from $-12$ by about $-0.01433$ at width 1 and $-0.000194$ at width $1/8$. The trip starts at $t=0$ with no correction for this preparation offset.

At $X$ compute the field $U$ and its comoving derivative $U'=\Gamma(u_t/N+Vu_x)$. Measure
$$
S=\frac{\omega}{\eta}\tan(U/4),\qquad
C=\frac{\ell}{4\eta}\sec^2(U/4)U',\qquad
\tau_{\mathrm{clock}}=\ell\,\Delta\operatorname{unwrap}(\operatorname{atan2}(S,C))/\omega .
$$
The exact flat moving solution gives the sine and cosine of the proper phase. Deformation in the well can bias this calibration. The separate trajectory readout integrates $N(X)/\Gamma$ in coordinate time, using no field phase. Neither readout uses the predicted geodesic.

## Results

| $\ell$ | $\omega$ | Transit | Centroid proper time | Clock time | Clock cycles | Point cycles | Initial energy |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0.8 | 51.05828 | 38.00789 | 38.40840 | 4.89031 | 4.75610 | 10.268793 |
| 1/2 | 0.8 | 50.46688 | 37.38245 | 37.42632 | 9.53053 | 9.51220 | 10.284459 |
| 1/4 | 0.8 | 50.43445 | 37.34890 | 37.34977 | 19.02208 | 19.02441 | 10.288216 |
| 1/8 | 0.8 | 50.43788 | 37.35286 | 37.35291 | 38.04736 | 38.04881 | 10.289143 |
| 1/4 | 0.6 | 50.43517 | 37.34973 | 37.34576 | 14.26503 | 14.26830 | 13.718323 |

The energy predictions are 10.289451 and 13.719269 respectively. At $\omega=0.8$ the width-dependent timing errors change sign. The phase radius $\sqrt{C^2+S^2}$ ranges from 0.769 to 1.142 for the widest packet and 0.9993 to 1.0036 for the narrowest on the finest grid. The corresponding fractions of energy within $4\ell/\eta$ of the centroid at arrival are 97.17% and 99.94%. Energy far from the core can shift the centroid. At width $1/4$ changing frequency moves the clock reading by about 0.0040 despite similar transit times.

## Checks and limits

Run **python3 run.py** with Python 3 and a C++17 compiler. A centered face-flux leapfrog update uses $h=\ell/m$, $\Delta t=h/2$, a second-order Taylor start and fixed zero endpoints at $\pm32$. The phase uses linearly interpolated centered derivatives. We interpolate the final tick to the crossing. The table uses $(4Q_{2m}-Q_m)/3$ with $m=16$ at $\omega=0.8$ and $m=32$ at $0.6$. Comparing to the previous mesh pair gives maximum transit spread 0.000207 and clock spread 0.000312 at $0.8$. At $0.6$ the clock spread was 0.00908 before extra refinement and 0.000531 after it. These are sensitivity diagnostics, not rigorous error bounds. The narrowest clock-centroid difference of 0.000053 lies below the clock spread.

Maximum relative energy drift on each finest mesh is below $2.4\times10^{-5}$. Enlarging the box to $\pm48$ at $\ell=1,m=16,\omega=0.8$ changes both time readings by less than 0.000006. A flat control at $\ell=1/2,\omega=0.8$ recovers transit 60 and proper time $60\sqrt{0.84}$ within 0.000008 after extrapolation.

This tests a moving internal oscillator on an imposed metric over one crossing. It does not establish asymptotic stability, universal clock behavior at finite width, or the emergence of the metric from the field.

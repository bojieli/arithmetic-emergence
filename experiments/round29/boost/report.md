# What can moving observers actually detect after radar synchronization?

Using one signal to define distance and synchronize clocks makes that signal travel at unit speed in both directions by construction. The stronger test changes the frequency and records the round-trip time on one clock. With locally matched pulse spectra, the moving and resting laboratories disagreed by 12.79% on a ratio of round-trip speeds at spacing 1/2. The disagreement fell to 0.386% at spacing 1/16. This finite-grid effect survives a change of clock synchronization. It approaches zero for the fixed physical frequencies tested.

## Two families of observers

The resting laboratory uses coordinate time t. A moving row of clocks has positions $x=vt+\xi$ at fixed offsets ξ. Its unadjusted clocks advance at rate R. We use the mean charge-center speeds v and relative phase rates R of the isolated Gaussian clock simulations in round 21 for launch parameters 0.6 and 0.8, harmonics 0 and 3. Each laboratory has many identical clocks of one kind. The 0.6 launches serve as a slower control. We apply the same calibration protocol without velocity-dependent fitting to 0.8 launches and independent spectra and lengths. As in round 22 these mean rates and speeds, measured over eight time units, are extrapolated to long flights. The apparatus is externally constrained to move inertially. No material rod is simulated.

Propagate a separate massless scalar wave with signed lattice frequency $\omega(k)=2\sin(kh/2)/h$ and the same base spacing h as the clocks. A pulse travels from one clock to a second clock fixed in the same row. In the coordinate oriented toward its destination the measured signal is the sum of
$$
a_k\exp[i k d-i(\omega(k)-w k)t],
$$
where d is the initial separation, and w is v on the outgoing leg and −v on the return leg. We use exact spectral propagation, trigonometric interpolation and peak intensity for detection. The receiver actively launches the return pulse with the prescribed spectrum at the detected peak. The two flight times can be computed independently by translation invariance. We assume ideal turnaround and no recoil.

## The part that synchronization fixes

At separation $d_0=16$ calibrate using a lattice-frame spectral amplitude centered on zero with Gaussian width 0.25. Call the forward and return flight times f and b. Define the radar coordinates by
$$
X'=\rho\xi,\qquad T'=Rt+\delta\xi,\qquad
\rho=R(f+b)/(2d_0),\quad \delta=R(b-f)/(2d_0).
$$
The remote clock then reads the midpoint of the two local timestamps at turnaround. The distance scale and time offset per unit separation are extended linearly to other sites. Calibration gives forward and reverse speeds exactly one. There is no independent test in this equality.

Two observers can use these coordinates to time the other's clock passing successive stations. For the rest observer, define $\rho_0$ by the same procedure at v = 0. The inferred magnitudes of the other's speed and the observed rates of the other's clock are
$$
V_{\mathrm{rest}}=\rho_0 v,\qquad V_{\mathrm{moving}}=\rho v/(R-\delta v),
\qquad Q_{\mathrm{rest}}=R,\qquad Q_{\mathrm{moving}}=1/(R-\delta v).
$$
With an exactly nondispersive calibration signal of speed c these speed estimates agree for any R. Agreement of the clock rates additionally requires $R^2=1-v^2/c^2$. In the simulations the largest speed mismatch for launch 0.8 was below 0.000006 on all grids. The largest rate mismatch fell from 0.03938 to 0.02955, 0.00917 and 0.00242 as h halved from 1/2 to 1/16. This comparison uses the chosen synchronization convention.

## Changing the test pulses

For any second pair of flight times F and B at separation d, the inferred forward and reverse speeds are $\rho d/(RF+\delta d)$ and $\rho d/(RB-\delta d)$. A different time convention $T''=T'+0.05X'$ changes them. Their harmonic mean
$$
C=\frac{2\rho d}{R(F+B)}
$$
is unchanged. The script verifies the cancellation numerically. This is the speed measured by a round trip with one emitter clock.

First use a common lattice-frame spectrum in each laboratory. At held-out lengths 32 and 48 and carriers 1 and 2, the maximum fractional difference of C between moving and stationary rows at launch 0.8 fell from 31.55% to 10.14%, 2.715% and 0.6905%. Merely changing the separation with the calibration carrier produced a discrepancy below 0.0073% throughout. But matching lattice-frame spectra gives different moving-emitter spectra. An observer detecting this difference might be detecting a feature of the preparation.

## A stronger test with identical local source spectra

Set the radar distance to 240 in each frame, using $d=240/\rho$. Both outgoing and returning emitters use a Gaussian frequency amplitude with local width 0.04 centered at local angular frequency 0, 0.30 or 0.45. To implement this preparation, write $\nu=(\omega(k)-wk)/R$ and use the increasing branch with
$$
a_k=\frac{\cos(kh/2)-w}{R}\exp[-(\nu-\nu_0)^2/(2\times0.04^2)] .
$$
The prefactor changes variables from wave number to local frequency. This controls the source-time waveform by engineering the launch spectrum. We supply knowledge of the dispersion for this comparison.

For harmonic zero and launch 0.8 the moving/rest ratio of C minus one at frequency 0.45 was −12.49%, −5.12%, −1.46% and −0.379% at the four spacings. There is an even simpler measurement that removes arbitrary constant distance and clock scales. Form the double ratio
$$
D=\frac{C_{\mathrm{moving}}(0.45)/C_{\mathrm{moving}}(0)}
{C_{\mathrm{rest}}(0.45)/C_{\mathrm{rest}}(0)}-1 .
$$
Each within-frame ratio needs only two elapsed times on the same clock. Its values were −0.127895, −0.052324, −0.014937 and −0.003862. This is a preferred-frame signature for this specified apparatus and signal model. It does not uniquely identify the microscopic law. Other effects that change delays with both velocity and frequency could produce a similar signature.

A narrowband prediction checks the scale. The group speed is $1-h^2 k^2/8+O(h^4)$, with $k\simeq R\nu/(1-w)$. Relative to the zero-frequency signal, the leading fractional round-trip delay correction is $h^2\nu^2 A/8$, where
$$
A=R^2\frac{(1-v)^{-4}+(1+v)^{-4}}{(1-v)^{-1}+(1+v)^{-1}} .
$$
In the continuum clock limit at v = 0.8, R = 0.6 this is A = 40.50617 versus A = 1 at rest. Thus the leading narrowband estimate at 0.45 is $D\simeq-h^2$, giving −0.00390625 at 1/16. This benchmark uses group delays. The code times peaks of finite packets.

## Numerical checks

Run python3 run.py with a C++17 compiler. There are 364 separate lattice-frame flights including box checks and 240 additional source-matched flights including repeats. The global grid search uses time increments 0.5 followed by 44 ternary refinements. Doubling the primary periodic length 1024 on selected flights changed peak times by less than 0.000002. In the locally matched test, doubling length 2048 changed peak times by less than 0.000005. The longest matched flight took about 736 time units. Its simulation uses a 900-unit search. Initial detector intensity in every matched run was below 2.5% of the launch peak, and the observed peak exceeded 82%. Pulse tails and an idealized peak detector are included. This protocol studies group transport. It makes no claim about the earliest nonzero disturbance or the observed vacuum speed of light.

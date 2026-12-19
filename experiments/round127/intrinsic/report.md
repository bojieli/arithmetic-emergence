# The field selected by a weak bound profile

At fixed action, the [sixth-power profiles](../../round126/scale/report.md) select the regime where the [two clock rates](../../round126/time/report.md) converge. In the first source harmonic, the estimated difference in clock phase per radian of binding phase falls from **.118** at ε=1 to **.00149** at ε=1/8 and **.0000933** at ε=1/32. The local charged clock's lag at the center stays close to **1.94 radians** on that same time scale.

These are predictions from a stationary radial envelope and a local homogeneous-field calculation. The source was solved in the envelope equations. The clocks were tested separately in fields of the resulting magnitudes. The calculation does not establish the existence of a stationary microscopic object or a clock embedded in it.

## What is held fixed?

N is the radial mass parameter, not the box length. Let a and b solve the normalized [radial equations](../../round125/dilute/report.md)

\[
-\Delta a-ba=\mu a,\qquad -\Delta b+N^6 b^5=a^2,\qquad \int_0^\infty \rho^2a^2d\rho=1.
\]

Use the scale conversion of R126 with scalar stiffness B, charged dispersion coefficient D, coupling α, and time averages \(E_j=\langle g^j\rangle\) of the unit-mean fast shape. The two source harmonics have different D and α. In the scaled physical coordinates,

\[
R_0^6=\frac{\epsilon^2 E_6 D^4}{B\alpha^4},\quad
F_0=\frac{D}{\alpha R_0^2},\quad
A_0^2=\frac{B F_0}{\alpha R_0^2},\quad
R=R_0/N.
\]
\[
\mathcal I=4\pi A_0^2 R_0^3 N,\quad
\Phi(r)=F_0N^2b(r/R),\quad m(r)=\epsilon\Phi(r),\quad
\nu=|\mu|D/R^2.
\]

Here m is the physical time-mean field, \(g_nm\) the instantaneous neutral deviation, and ν the positive detuning from the free carrier frequency. One binding radian takes time \(1/\nu\). This uses the envelope frequency eigenvalue μ, which differs from the total binding energy per action.

Since D, B and α approach finite positive limits, \(R_0\propto\epsilon^{1/3}\), \(F_0\propto\epsilon^{-2/3}\), and \(\mathcal I\propto N\epsilon^{-1/3}\).

* **Fixed action.** Recompute N at each ε to keep the action at its ε=1 value. Then \(N\propto\epsilon^{1/3}\). The radius, detuning and normalized mean Φ approach finite values, whereas the physical mean m is proportional to ε. For source 1 starting at N=1, the reference action is 361,340. At ε=1/8 and 1/32, N becomes .381403 and .239385, and the central m falls to .000867203 and .000215219. The central Φ approaches .006884.
* **Fixed N.** The action increases upon refinement, the radius shrinks and the central m scales as \(\epsilon^{1/3}\). At N=1, source 1 has m=.00583691 at ε=1/8 and .00367695 at 1/32. The normalized means are .046695 and .117663. We flag peak Φ above .1 as a weak-field sensitivity check. At fixed N, extrapolating the unsaturated radial solution all the way to ε=0 is unjustified.

Between d=1/ε of 8 and 16, the measured power of ε in m at the center was 1.00845 for fixed action and .33335 for fixed N. The corresponding powers in the total split per binding radian were 2.0015 and .0469. The fixed-N sextic contribution alone had exponent −.00064. These are exponents of the converted numerical solutions.

## The phase of the source and the phase of a local clock

Compute the exact four-tick frequency Ω in a spatially uniform neutral field of magnitude m at each radius. The local self-lag is \([\Omega_s(0)-\Omega_s(m)]/\nu\), taking s to be the source's charged harmonic. The linear estimate simplifies to

\[
\frac{\alpha\Phi(r)}{\nu}=\frac{b(r/R)}{|\mu|}.
\]

This explains why the ratio is nearly independent of harmonic and refinement. Integrating the radial Schrödinger equation against a gives \(K-Q=\mu\), with \(K=\int\rho^2(a')^2d\rho\) and \(Q=\int\rho^2a^2 b\,d\rho\). The action-weighted linear lag is consequently

\[
\frac{Q}{|\mu|}=1+\frac K{|\mu|}.
\]

It is about 4/3 on the sampled branch. The gradient term subtracts about one third, leaving the single binding radian. This accounts for the difference between the local potential-induced rate and the overall eigenfrequency. At N=ε=1, the linear core lag is 1.93764, and the held-frequency computation gives 1.93752 and 1.93749 for sources 1 and 2, respectively. The action-weighted held values are 1.33329 and 1.33328.

## What separates the clocks?

Use the same pair regardless of source species. The neutral transverse cosine and the second charged harmonic have identical vacuum frequencies. Define the total split as \([\Omega_{N,1}(m)-\Omega_C(m)]/\nu\), with subscripts N and C indicating neutral and charged probes and the second subscript the coefficient of \(S^6/6\). The sextic part replaces \(\Omega_C\) by \(\Omega_{N,0}\). The remainder is the difference from the spatial filter already present with no restoring potential. Both contributions are positive on the sampled positive-field branch.

Let \(H=\langle(g_ng_{n+1})^{-1}\rangle\) and \(\omega_2\) be the common vacuum frequency. In the weak, soft regime the sextic shift alone per binding radian is approximately

\[
\frac{5H\epsilon^2 E_6\Phi^4}{2\omega_2\nu}
=\frac{5HB}{2\omega_2 D}\frac{N^6 b^4}{|\mu|}.
\]

The identity on the right follows by inserting the profile scales. It accounts for the persistence of the sextic phase at fixed N across the weak-field range. At fixed action the factor \(N^6\) falls as ε². The filter contribution scales approximately as \(\epsilon^2 b/|\mu|\) because it carries an extra spatial eigenvalue and is linear in Φ at low amplitude. It therefore dominates sufficiently far from the core.

For source 1 at N=ε=1, the physical mean is .0116912 at the center, .00733182 at one rms radius and .000799162 at ten rms radii. The local lags there are 1.93752, 1.21512 and .13245 per binding radian. The respective total splits are .118114, .059998 and .006038. The isolated sextic contributions fall much faster, from .029794 to .004608 and then \(6.50\times10^{-7}\). The action-weighted total split is .069768. For source 2 the core mean is .0128729, the core split .110734 and the action-weighted split .062917.

At ε=1/8 with source 1 and N=1, the core split is .03224, including .03085 from the sextic term. The two contributions become equal at 1.92 rms radii. Holding the reference action fixed instead gives .001495 at the core, including .0001012 from the sextic. In this case the filter dominates throughout. For source 2 the fixed-action core split falls to .001322 at 1/8 and .00008251 at 1/32. These phase differences are relative to the same binding-time convention. They do not assert a frequency difference between all possible clocks.

## Checks and qualifications

The 180 primary solutions cover two source harmonics, five initial N values, both refinements and nine d values. The 40 shared scale rows match the R126 conversion to \(2.3\times10^{-16}\) relative. Doubling radial log spacing from .005 to .01 on 24 selected cases changed the reported means by at most .0035% and total splits by .0054%. The action-weighted rates use interpolation in field amplitude. Changing polynomial degree from 16 to eight changed the averages by less than \(2\times10^{-15}\) binding radians for profiles with peak Φ at or below .1. These checks concern discretization and calculation, without bounding physical model errors.

As a follow-up, the [nonlinear trajectory check](check_frozen.py) used the fields obtained at 50 combinations of radius and profile. Opposite probe launches of amplitude \(10^{-5}\epsilon\) were projected and fitted over 200 scaled time units using the R126 physical recurrence. The largest discrepancy in the total split, after dividing fitted frequency differences by ν, was \(1.90\times10^{-8}\) binding radians. The largest isolated-sextic discrepancy was \(2.46\times10^{-8}\). The tiniest tail shifts are unresolved by that test. This is an extrapolation of fitted local rates, not a simulation lasting one binding time.

The approximate source equation omits anisotropy, finite-volume offsets, radiation and corrections to the linear force law. The local calculation freezes a uniform field separately at each radius. It excludes probe transport, carrier gradients, charged-background mode mixing and source response to probe motion. In particular a small computed split may be below errors from those omitted effects. Testing the full coupled tangent on an inhomogeneous charged solution is the next stronger comparison.

Run `sh replay.sh`. The replay reads the archived R125 radial solver, R126 scale conversion, R126 time transfer and nonlinear solver. results.json (`results.json`) holds all radii, averages, and scale diagnostics, checks.json (`checks.json`) mesh and logarithmic-slope checks, crossover.json (`crossover.json`) local term equality radii and frozen.json (`frozen.json`) the separate finite-time fits. A null crossover means the filter already dominates at the center.

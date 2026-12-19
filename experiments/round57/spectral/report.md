# A radial prediction of loss and return after a local write

**Two radial modes explain why the radius-four write can leave the core and later reappear.** They carry 86.0% of the written squared field norm and have a predicted relative phase cycle of about 40.6 laboratory time units. Using eleven modes and the actual periodic logarithmic coefficient predicts a dip below one half at +60 and recovery by +96. It overpredicts the return at +120. The result is a continuum surrogate for the moving experiment. The discontinuous mask makes the velocity-weighted result sensitive to the spatial cutoff.

## Limit equation and periodic coefficient

Keep the period-five internal cell of round 52. Let the long spacing H tend to zero with short spacing $H/5$ and fixed short stiffness $\kappa=0.25$. Long steps act within each cell label and give an ordinary three-dimensional Laplacian at leading order. The short steps retain a cell Laplacian. In the first central harmonic, at zero slow wavevector, take its lowest eigenvector with eigenvalue $\lambda=1.0335520108566285$ from the five-site operator $4-2\cos(2\pi i/5)-X-X^{-1}$. The internal W profile is constant on the cell. The neutral carrier in its rest frame is
$$
U(\rho,t)=G(\rho)f(t),\qquad G=e^{-\alpha\rho^2/2},\quad
f''=(-1.3+\alpha\log f^2)f,\quad f(0)=1,\quad f'(0)=0,\quad \alpha=0.1.
$$

Linearizing the full real force about U decouples the cell eigenvectors because its derivative is uniform within each cell. The spatial envelope d of the tag satisfies
$$
d_{tt}+[-\Delta+\alpha^2\rho^2+1-2\alpha+\kappa\lambda-\alpha\log f^2]d=0.
$$
The confining quadratic potential is the logarithm of the carrier envelope. It applies to an infinitesimal perturbation of that background. In the blank run there is no differentiable logarithmic force at zero and this prediction does not apply.

The isotropic oscillator in three dimensions has radial eigenvalues $\alpha(4n+3)$ in angular order zero. Each component therefore satisfies
$$
y_n''+[1.1+\kappa\lambda+0.4n+Q(t)]y_n=0,\qquad Q(t)=-0.1\log f(t)^2 .
$$
The coefficient is singular at isolated crossings, where the pointwise derivative does not exist. Its logarithmic singularity is integrable. The linear calculation uses the resulting integral equation through those times. No uniform nonlinear error bound across carrier zeros or Gaussian tails is assumed.

The first integral is $f'^2=1.4(1-f^2)+0.1 f^2\log f^2$. With $f=\cos\theta$ on the decreasing half-cycle,
$$
dt=\frac{d\theta}{\sqrt{1.4+0.1\cos^2\theta\,\log(\cos^2\theta)/\sin^2\theta}} .
$$
The endpoints use the limiting speed. A phase interval of π gives a Q period of 2.715920834 and a mean Q of 0.136723546. We partition that interval into even numbers of cells. Each cell uses the midpoint time weight and integrates $2\log|\theta-\pi/2|$ analytically, adding the smooth remainder at the midpoint. A constant-frequency oscillator transfer matrix on each cell gives the fundamental matrix $M_n(t)$ from zero. Full periods use the monodromy matrix.

The folded Floquet frequencies $\arccos[\mathrm{tr}(M_n(P))/2]/P$ of the first two modes are 1.10513606 and 0.93995959. Their difference gives $2\pi/(0.16517647\sqrt{1-0.35^2})=40.61$ laboratory units. It suggests a beat scale, with additional modulation and higher modes preventing an exact recurrence. None of modes 0 through 10 has an unstable Floquet multiplier. In a numerical scan to 1600, only 401 and 963 showed growth, about $2.50\times10^{-4}$ and $8.94\times10^{-5}$ per unit rest time. These small excesses persist on phase refinement but are not certified bounds. Both lie far beyond the spatial frequencies used for the primary lattice comparison.

## Expansion of the mask

Put $x=\alpha \rho^2$ and $h_n=\Gamma(n+3/2)/[\Gamma(3/2)n!]$. Normalize spatial squared norms by $\int G^2\,d^3x$. Then $\psi_n=G L_n^{1/2}(x)/\sqrt{h_n}$ is orthonormal in that convention. For a sharp write $G\,{\bf1}_{\rho\le R}$ let $s=\alpha R^2$. Integration against the basis gives
$$
c_0=\mathrm{erf}(\sqrt s)-2\sqrt{s/\pi}\,e^{-s},\qquad
c_n=\frac{2s^{3/2}e^{-s}L_{n-1}^{3/2}(s)}{\sqrt\pi\, n\sqrt{h_n}},\quad n\ge1.
$$
The latter integral follows by differentiating $x^{3/2}e^{-x}L_{n-1}^{3/2}(x)$. Total mask power is $c_0$ by direct integration, so the fractional ground contribution is also $c_0$. Nonzero higher orders arise without exciting new internal eigenvectors.

|R|Ground fraction|First excited fraction|Fraction through n=10|
|---:|---:|---:|---:|
|2|0.15053|0.16216|0.81949|
|4|0.63819|0.22207|0.94068|
|5|0.82820|0.10790|0.97369|
|6|0.93421|0.03165|0.98793|
|8|0.99491|0.00062|0.99882|

Near radius eight the perturbation is almost a pure ground Gaussian. Its field fraction inside a radius-five core should remain near $c_0(5)=0.8282$. At radius two the first two modes carry only 31.3%, so the simple beat estimate has little predictive authority there.

## Preparing the prediction

The exact moving launch and writing hypersurface in the finite grid are not radial in the carrier rest frame. We retain only the center proper time, using $\sigma=\sqrt{1-0.35^2}$, and approximate both the write and radius-five detector by simultaneous rest spheres. Set $t_0=60\sigma$ and $F=\sqrt{1.3+\kappa\lambda}$. The ground pilot quadratures at the write are $b=M_0(t_0)(1,iF)^T$. At elapsed laboratory time T the field and velocity coefficients are
$$
\binom{y_n}{\dot y_n}
=c_n M_n(t_0+\sigma T) M_n(t_0)^{-1} b .
$$
The complex numbers represent two real quadratures of the central harmonic. Common sign and amplitude factors cancel. This assumes an ideal rest pilot through the checkpoint, equal masks on field and rest velocity, no axial phase tilt in the rest coordinates and no adjustment from measured trajectories. A finite two-slice lattice write, position-dependent simultaneity, lab velocity derivatives, lattice dispersion, nonlinear mixing and finite-box effects can change the observed power.

Use $Z=\sum_n(|y_n|^2+|\dot y_n|^2)$ and integrate the reconstructed squared field and velocity inside radius five to obtain $Z_5$, retaining all cross terms there. Predict the moving fraction $Z_5/Z$, total gain $Z/Z(0)$ and local gain $Z_5/Z(0)$. Receiver leakage here means $1-Z_5/Z$. It does not imply loss of energy to infinity. Orthogonal radial modes exchange no amplitudes in the linear equation, yet their interference redistributes the local norm. For the primary comparison use $n=0,\ldots,10$, the orders with excess stiffness $0.4n\le4$, chosen by comparison to the maximum long-hop lattice stiffness along one axis at H=1. This is a modeling choice. The lattice has three axes, a cell spectrum and no exact radial cutoff at this value.

|R|+24|+36|+60|+96|+108|+120|
|---:|---:|---:|---:|---:|---:|---:|
|2|.113|.327|.354|.305|.423|.497|
|4|.473|.823|.474|.631|.592|.876|
|5|.613|.858|.623|.712|.723|.929|
|6|.722|.852|.721|.767|.786|.892|
|8|.816|.831|.803|.818|.816|.839|

These are predictions of the moving fraction. The radius-five and radius-six predictions use the same parameters and no fitted observations. In the radius-four W data the corresponding fractions are about .513, .828, .444, .662, .595 and .758. The surrogate reproduces repeated departures and recoveries but misses the half-fraction decision at +24 and overstates the last value by about .118.

## Comparing the periodic and averaged models

Use unshifted, zero-phase, nonblank records. We took the radius-two screen through +60 from round56/write and the larger trajectories through +120 from round57/work (radii four and eight) and round56/window (radii five and six). At each radius use all 12-unit samples including zero. The table gives minimum to maximum root mean square errors over the W, X and diagonal axes. The averaged control replaces Q by its period mean in both pilot and post-write propagation. The rest-time control sets $\sigma=1$.

|R|Fraction error|Mean-Q fraction error|Rest-time fraction error|Total gain error|Mean-Q total gain error|
|---:|---:|---:|---:|---:|---:|
|2|.094–.103|.119–.127|.127–.139|.082–.089|.331–.360|
|4|.049–.055|.112–.116|.101–.105|.143–.159|.491–.514|
|5|.035–.042|.087–.092|.089–.090|.166–.190|.583–.607|
|6|.025–.028|.053–.058|.052–.054|.175–.203|.642–.664|
|8|.024–.030|.024–.030|.021–.028|.183–.213|.672–.695|

The time dependence matters strongly for total gain. It improves the radius-four fraction fit. The radius-eight fractions are nearly stationary and afford little discrimination. The rest-time control actually gets more of the sparse radius-four half-fraction decisions correct despite larger continuous errors. Threshold agreement alone is inadequate.

## Frozen unit-time predictions

After seeing sparse radius-four records, we froze the eleven-mode predictions for all integer times before scoring the dense round57/contiguous observations. The protocol and prediction file have local SHA-256 digests. The test repeats the same trajectories at a finer measurement cadence, with no new randomized runs. Only the moving fraction and associated gains are compared. The actual protocol additionally checks spatial controls, blanks, sign and margin.

|Axis|Fraction RMS error at 0–120|Correct half-fraction decisions / 121|Fraction RMS error at 96–120|Lowest observed late fraction|
|---|---:|---:|---:|---:|
|W|.04987|109|.04987|.56371|
|X|.04911|111|.04676|.56523|
|Diagonal|.04689|106|.04368|.56999|

The predicted late minimum is .52339. All 75 late half-fraction decisions agree. Outside the late window the predictor places failures near +20 and +60. The measured fraction is below one half at +19 to +21 for W and +18 to +22 for X. The diagonal has no first failure there. All three directions are below one half from +57 through +70. The surrogate instead predicts intermittent failures between +55 and +67. A spherical approximation assigns identical predictions to every axis and cannot resolve the differences among them. An always-above-half classifier would get 104, 102 and 107 of 121 correct respectively. The diagonal result illustrates how an overpredicted early dip can erase the advantage over that simple rule.

## Cutoff dependence and limits

The characteristic function multiplying G has a jump at R. Its spatial gradient includes a surface measure, so the written continuum state lacks a finite squared gradient integral. The oscillator stiffness sum $\sum 0.4n c_n^2$ diverges even though the field norm converges. The lattice and a finite modal projection each regularize that edge differently. A field-plus-velocity statistic at later times can be particularly sensitive to the energy carried by large n.

|Number of modes|R4 field power retained at write|Excess stiffness sum|+120 moving fraction|+120 field-only fraction|
|---:|---:|---:|---:|---:|
|4|.89629|.0751|.8989|.9043|
|11|.94068|.1388|.8763|.9115|
|26|.96465|.2378|.8337|.9011|
|101|.98203|.4691|.7697|.8949|
|401|.99098|.9347|.6732|.8918|
|1601|.99548|1.8654|.5435|.8902|

The sparse W fraction error at radius four falls from .208 with only the ground mode to .093 with two, .055 with eleven and .045 with 26, then rises to .209 at 1601. Changes of this size preclude interpreting the eleven-mode answer as a converged velocity-sensitive continuum prediction. A smooth finite-thickness write would define a different problem with controlled gradient energy.

Run Python 3 on run.py with a C++17 compiler. It compiles modes.cpp in a temporary directory and reads archived field outputs without new field simulations. Predicted rows contain moving fraction, total gain, local gain and field-only moving fraction. The main calculation uses 4,096 phase intervals and Simpson integration over 400 intervals to radius five. Doubling both changed the eleven-mode fractions on the 12-unit samples across all five radii by less than $10^{-7}$. Monodromy determinant errors were below $3.2\times10^{-14}$. Numerical quadrature error is much smaller than model and cutoff uncertainty. No claim about unbounded retention, the admissibility of a sharp continuum write, or autonomous storage follows.

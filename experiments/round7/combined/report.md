# Simultaneous waves, a localized probe and feedback in a single lattice

The combined experiment uses a scalar lapse field on a one-dimensional periodic line. A prescribed static source generates the initial background. Two linear scalar channels and a nonlinear sine-Gordon field then evolve together with the background. All three couple through the same chosen lapse. The purpose is to test whether they approximate a common timing law and how the comparison changes with feedback. These equations supply that coupling explicitly. They do not derive it from arithmetic or implement the Einstein equations.

## Fields, energy and integration

Use a ring $[-40,40)$ of pitch $h=1/R$ and timestep $h/5$. Define $Dq_i=(q_{i+1}-q_i)/h$, $Jq_i=(q_{i+1}+q_{i-1}-2q_i)/h$, $N_i=e^{-g_i}$ and $\bar N_i=(N_i+N_{i+1})/2$. The second difference J contains **one** inverse power of h. The static source is $I_i=I_0\,\mathrm{sech}^2(x_i/6)$, normally $I_0=0.07$. Initially $r=\dot g=0$. Sixty fixed-point steps solve the static equation without probe contributions by tridiagonal inversion on an even half-ring and reflection,

$$
0=0.35^2 (Jg)_i/h-0.45^2g_i+N_i I_i.
$$

The maximum static residual in these runs was below $1.8\times10^{-13}$. The background has energy density
$[r_i^2+0.45^2g_i^2+0.35^2(Dg_i)^2]/2+N_iI_i$.
Add the following density for each channel $l=W,Y,S$, with $B_l=1,1,\ell$ respectively and $\ell=0.25$,

$$
\epsilon B_l\left[
\tfrac12 N_i p_{l,i}^2+\tfrac12\bar N_i(Dq_{l,i})^2
+\mathbf1_{l=Y}\tfrac12 N_i(Jq_{l,i})^2
+\mathbf1_{l=S}N_i(1-\cos q_{l,i})/\ell^2
\right].
$$

Total energy is h times the sum. Probe momenta are scaled to give $\dot q=Np$, with $\dot p$ the negative q-gradient of each channel energy divided by $h\epsilon B_l$. At $\epsilon=0$ take the test-field limit of these equations. The background force is the negative g-gradient of total energy divided by h. The symmetric integrator applies a potential half-kick, probe kinetic half-step, full background kinetic drift, then the two half-steps in reverse order. Both probe subflows update r through the lapse derivative. At zero feedback the monitored energy excludes every probe. Its constancy then checks the background alone. At positive feedback the sampled maximum absolute energy drift is below $1.73\times10^{-7}$ over the tested runs, sampled every 0.2 time units before stopping. This does not bound the error of each trajectory.

W and Y start at zero momentum with displacement $\exp[-(x+12)^2/(2\cdot0.9^2)]$. They split into two traveling pulses. Y has a higher spatial difference energy vanishing as $h^2$ for smooth fixed-wavelength data. These two scalar channels do not establish electromagnetic polarization. S starts with a boosted flat-space breather profile using $v=0.4$, $\gamma=(1-v^2)^{-1/2}$, $\eta=0.6$, $\omega=0.8$, $X=\gamma(x+12)/\ell$, $s=\eta X$, $t'=-\omega v X$ and $y=(\eta/\omega)\sin(t')/\cosh(s)$. Its initial displacement and scaled momentum are

$$
q_S=4\arctan y,\qquad
p_S=\frac{4\gamma\eta[\cos(t')+(\eta/\omega)v\sin(t')\tanh s]}{\ell\cosh s(1+y^2)}.
$$

This is an initial condition, not an exact breather solution on the changing background.

## What is measured

On the **initial** lapse evaluate light time, point transit and particle proper time by trapezoidal integration from −12 to 12. Their respective integrands are $1/N$, $1/(Nu)$ and $N/(Eu)$, where $E=\gamma N(-12)$, $u=\sqrt{1-(N/E)^2}$. These are static benchmarks even when feedback changes N. The center clock integrates the actual center lapse to coordinate time 30. It is a quadrature, not an independently evolved oscillator. The center column is the initial value.

At x=12 the W and Y readouts are maximum displacements before t=36 with quadratic interpolation. The S readout tracks its energy centroid in the chosen coordinate chart using mid-edge locations for gradient energy. It records the first sampled crossing of x=12, with linear interpolation between neighboring ticks near arrival. The code uses sparse checks before the static point prediction minus five and asserts arrival later than that prediction minus four. This guard limits interpretation for much earlier arrivals. The core fraction uses terms indexed by sites within $4\ell/\eta$ of 12 at the crossing sample. The centroid is chart dependent and would be problematic across a periodic seam. A missing arrival by the horizon 65 is coded −1 and core 0 is a placeholder.

## Results and limitations

At $I_0=0.07$, $R=96$, the static center lapse is 0.771085, optical time 27.631441, point time 50.376723 and point proper time 36.966096. This self-consistent static solution differs from the separately prescribed sech-squared lapse in the inverse clock study.

| R | Feedback | W peak | Y peak | S centroid crossing |
|---:|---:|---:|---:|---:|
|16|0|27.65221|27.41684|50.74752|
|32|0|27.63664|27.57289|50.47119|
|64|0|27.63274|27.61667|50.40414|
|96|0|27.63202|27.62487|50.39181|
|96|0.00001|27.63211|27.62496|50.92235|

At R=96 the clock integral changes from 23.132546 to 23.131386. The zero-feedback centroid trails the point estimate by 0.01508. With feedback 0.00001 the discrepancy is 0.54563. At R=64 increasing feedback to 0.0001 yields arrival at 60.30410. At 0.001 the centroid ends near 9.08544 without recorded crossing by 65. This does not establish permanent trapping. In every crossing run more than 99% of S energy is in the indicated region at arrival. A flat-source control at R=64 gives point time 60 and centroid time 60.01980. Finite width, lattice dispersion, and feedback all affect the comparison. Comparing a moving-background trajectory with an initial static quadrature cannot isolate a violation of metric coupling.

Run `python3 run.py` with a C++17 compiler. The driver compiles `system.cpp` in a temporary directory and writes 13 dimensionless simulation cases to `results.json`.

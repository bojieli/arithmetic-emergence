# The quantity behind multiplication is a signed area

A further test separates two mechanisms that give the same product on a carefully chosen family of inputs. One is an integer action on cycles of a torus. The other is a continuously tunable area in a control plane. They agree on a calibration set but respond differently to deformations.

## Discrete theorem and counting cost

Let (u,v) count cumulative signed X and Y pulses in the shear experiment. A pulse of either type raises or lowers the corresponding coordinate by one. From a starting point (x₀,y₀,z), the internal y at each step is y₀+vz. Each X pulse adds $(y_0+vz)\Delta u$ to x. On any closed control word,

$$
\Delta x = z\sum v\Delta u=z\oint v\,du .
$$

This is clockwise signed area with multiplicity, including for self-intersecting loops. A rectangle of sides a and b therefore gives ab. Backtracking contributes zero. Combining closed loops adds their areas. Reversing orientation negates the result. **The integer is a record of the ordered path even when the two control counters finish at zero.** With z taken around its unit circle the integer is a winding, while one finite sample can alias it modulo the grid size.

An exact complexity bound follows. If a closed axis-aligned word of length L has h positive horizontal and v positive vertical steps, it has as many matching negative steps. Its vertical span is at most v. The h rightward terms minus h leftward terms have absolute value at most hv. Hence $|A|\le hv\le L^2/16$. Balanced rectangular words achieve the bound for L divisible by four. There is no unlimited multiplication from a fixed number of unit shears. For a square output of magnitude n², 4n pulses are necessary and sufficient in this alphabet.

**Enumeration.** area.py tests all 65,536 words of length eight. Of 4,900 closed words, 2,156 give zero. For each sign there are 1,008, 308, 48 and 8 words of absolute area 1, 2, 3 and 4 respectively. The direct state update and independent shoelace formula agree on every closed word. This finite test does not substitute for the length bound.

## An autonomous comparison with the same calibration answers

Take an internal reference oscillator $\dot c=-s,\ \dot s=c$, starting at (1,0). Let $\dot\theta=1+w c$, with $|w|<1$. One oscillator pair (p,q) rotates with this angular speed, starting at (a,0). A second pair (r,v) rotates at $m\dot\theta$, starting at $(b\cos\phi,b\sin\phi)$. With u=a−p, couple a real memory to the two oscillators by

$$
\dot H=v\dot u/\pi=v q(1+w c)/\pi,\qquad H(0)=0.
$$

The drift law has no explicit time and no target value. At each return of the reference oscillator, over one period the increment is

$$
\Delta H=\frac{ab}{\pi}\int_0^{2\pi}\sin(m\theta+\phi)\sin\theta\,d\theta
=\begin{cases}ab\cos\phi & m=1,\\0&m=2.\end{cases}
$$

Here amplitudes are prepared inputs. The bilinear transducer, ideal integrator, normalization and phase relation are supplied engineering resources. This model removes the external pulse timetable but **already contains a multiplication coupling**. It does not derive a multiplier from the successor alone. Its memory is real valued and unbounded. No device reads or halts itself. Physical dissipation and noise are omitted.

**Simulation.** A fourth-order Runge–Kutta solve of all seven real coordinates used 256 and 512 intervals per reference cycle. On the 81 ordered pairs a,b from −4 through 4, run five conditions: common phase, common phase with w=0.85, phase lag π/3, lag π/2, and the second harmonic. The last three retain the same speed warp. For these 405 runs the largest fine-grid deviation from the formula was below 0.000001, the largest grid change below 0.000004. The numerical integrator uses only the differential equations. The exact integral is the validation oracle.

**Physical discrimination.** With a=3 and b=4, both calibrated versions give 12. A shared time warp should preserve both. A lag of π/3 in the oscillator experiment predicts 6 while a continuous deformation of a measured circle map that keeps its winding and never loses the signal must keep 12. Vary the lag continuously and reconstruct the full response as a function of the probe coordinate, monitoring zeros. The mechanisms are distinguishable even if both fit every in-phase integer pair. Smooth noninteger variation is evidence against a winding-only decoder under the nonvanishing hypotheses. Failure of an amplitude integrator to preserve an integer is not a violation of topology. A phase offset is not automatically a homotopy in a given device. Check that prerequisite experimentally.

Run python3 area.py in this directory. The result table is area.csv and the exact histogram is loops.json.

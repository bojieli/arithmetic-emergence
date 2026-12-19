# Finite probes disturb the supported clock profile

**Question.** The previous propagation test assumed a static rate. Can the wave itself be included in the same energy budget as the trapped source and the dynamical rate field? In this continuum-inspired lattice Hamiltonian the answer is yes. The static prediction is recovered in the combined weak-probe and fine-grid limit. The rate and delay change at second order in the probe amplitude. The energy transferred away from the wave starts at fourth order.

## Reciprocal dynamics

Let $g_*$ be the supported profile, $N_*=e^{-g_*}$ and $ρ=m^2g_*-c^2Δ_hg_*$ with $c=0.35$, $m=0.45$. Keep the trapped oscillator actions $I=ρ/N_*$ fixed. Write $w=g-g_*$ and $N=N_*e^{-w}$. The rate-plus-trapped energy above its minimum is exactly

$$
H_b=h\sum_i [(v_i^2+c^2(Dw)_i^2+m^2w_i^2)/2+ρ_i(e^{-w_i}-1+w_i)].
$$

D is the forward difference per unit length. Use normalized site E and edge B fields, physical amplitudes AE and AB. Define

$$
H_w=\frac{A^2 h}{2}\sum_i[N_i E_i^2+\bar N_i B_i^2],\qquad \bar N_i=(N_i+N_{i+1})/2.
$$

The wave satisfies $\dot B=-D(NE)$ and $\dot E=-D_-(\bar N B)$ with backward difference $D_-$. The reciprocal force is

$$
\dot w_i=v_i,\qquad
\dot v_i=c^2Δ_hw_i-m^2 w_i+ρ_i(e^{-w_i}-1)
+A^2N_i[E_i^2/2+(B_i^2+B_{i-1}^2)/4].
$$

At fixed N the two wave terms cancel by summation by parts. Differentiating N gives exactly the negative of the rate work due to the last term, so $H_b+H_w$ is conserved. The wave permits nonzero mean B on the periodic ring. This is the real field version of the propagation model. It makes no claim of exact integer updates or exact energy conservation in a rounded recurrence.

**Small-signal prediction.** At fixed mesh and finite time the normalized equations are smooth in $A^2$. Starting from w=v=0 gives $w,v=O(A^2)$ and hence $H_b=O(A^4)$ because the background has zero first variation. The centroid changes by $O(A^2)$ when the detector denominator at zero amplitude is nonzero. These orders need not be uniform over arbitrary propagation times or refinements.

## Test

Period 128, same two nearest periodic images of the log profile as in the source test. Initialize NE on sites and $\bar N B$ on edges to $[\max(0,1-(x+16)^2/4)]^5$. The positive orientation travels toward increasing x. The zero row evolves a normalized tracer with its source disabled. All other rows include the wave's full reaction. No external restoration of N is used.

Between −12 and +12 measure the difference of $E^2$ time centroids over [0,40]. Also average the local clock reading $\int_0^t N_i(s)ds$ with the same weight. A separate ray launched at −16 solves $dx/dt=N(x,t)$ on the actual background via Heun stepping and spatial interpolation. A ray follows one characteristic whereas a finite pulse samples many and can change its own shape.

|A|Centroid shift vs tracer|Maximum rate change|Wave energy loss by t=40|
|---:|---:|---:|---:|
|0.0125|0.000783|0.000446|0.000000711|
|0.025|0.003135|0.001770|0.00001124|
|0.05|0.012621|0.006860|0.00017106|
|0.1|0.051875|0.026755|0.00228950|
|0.2|0.239671|0.104964|0.02193416|
|0.4|1.754624|0.419044|0.12371866|

At the two smallest amplitudes doubling A multiplies delay by 4.01 and transferred energy by 15.80. At A=0.4 the support gains 0.123719 from an incoming 0.173806. The coordinate centroid is 29.27733, the ray interval 29.20650, and the endpoint clock centroid difference 28.67940. The squared-field detector integral at +12 is just 41.2% of the corresponding integral at −12. That ratio is not an energy flux. The energy loss refers to the global Hamiltonian at this time and need not be irreversible.

## Numerical audit

Run `python3 run.py` using a C++17 compiler. A symmetric split advances the gradient, wave kinetic and rate kinetic terms with $dt=h/4$. Both wave substeps update v. For $h=0.1,0.05,0.025$ the tracer centroids are 27.58328, 27.53473, 27.52271. The analytic static limit is 27.51871112 and the finest ray yields 27.51870862. The finest-grid effect at the smallest amplitude is less than its absolute tracer discretization error. Paired subtraction matters. The shift at A=0.025 is 0.002229, 0.002961, 0.003135 under refinement. Second-order extrapolation using the final two meshes gives 0.003193, an estimate rather than a certified error bound. Sampled every 16 steps, the maximum conserved-energy deviation divided by incoming wave energy is below $1.51\times10^{-6}$ on the finest grid. The tracer uses normalized wave energy drift alone.

The action distribution supporting the well, universal rate coupling and initial data remain model inputs. This shows how a finite probe and its source interact within the specified Hamiltonian. It does not demonstrate spontaneous formation of the background, a three-dimensional gravitational law or exact backreaction of the integer wave algorithm.

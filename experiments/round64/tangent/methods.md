# Predicting two phases from a single neutral evolution

## Dynamics and tangent

Each spatial point has five real numbers, indexed by a residue $r$ modulo 5. Spatial coordinates $(x,y,w)$ lie on periodic grids $500,150,500$ with spacing 0.2. A positive y step increments $r$ by $x$ modulo 5. A negative y step reverses it. Other links leave $r$ fixed. At each point define $L$ as the sum of neighboring differences over both signs of each axis, with weight 0.25 for the nearest steps and 1 for steps of five. The latter have no residue twist. Every step lasts $\tau=0.2$.

The neutral packet $b$ is identical in each residue and obeys
$$
b_{i+1}=2b_i-b_{i-1}+\tau^2(Lb_i+F(b_i)),\quad
F(b)=b[-1+0.1\log\max(b^2,10^{-100})].
$$
The neutral field and both initial slices of the perturbation come from a specified Gaussian packet with a Lorentz-type boost applied at launch. This fixes the microscopic state and phase. A separate finite-amplitude moving pilot is required by the **writer** in the target simulations. No pilot is used in computing the spatial forecast.

The first variation is the derivative of the recurrence with respect to perturbation amplitude. We propagate this variation, scaled by the known 0.004 launch amplitude, using
$$
z_{i+1}=2z_i-z_{i-1}+\tau^2(Lz_i+F'(b_i)z_i).
$$
Above the numerical floor, $F'(b)=-0.8+0.1\log b^2$. Below it, $F'(b)=-1+0.1\log(10^{-100})$. At equality the implementation takes the latter branch. The ideal unregularized logarithmic force is singular in its derivative at zero. An arbitrarily small perturbation can be large relative to a field near a crossing. This test measures the actual approximation error for one amplitude and regularization.

An internal perturbation $\Re[Z\exp(4\pi ir/5)]$ has two real degrees of freedom. Every y step contributes an extra phase factor $\exp(\pm4\pi ix/5)$ to the complex neighbor term. Because $F'(b)$ is independent of $r$, the evolution of this coefficient is complex linear. Multiplying it by a constant phase at writing therefore multiplies its entire future by that same phase. The finite-amplitude target is nonlinear and can violate that approximation. Our implementation uses the original five real copies throughout, eliminating any ambiguity about the projected operator.

At writing the forecast projects the first variation onto the second harmonic and halves its amplitude inside a sphere of radius eight around the neutral center. It zeros the perturbation outside. The same mask is applied to both time slices. The forecast continues to propagate the truncated perturbation on the freely evolving neutral field. No fitting to a later phase occurs. The full nonlinear test data instead come from copying half of the exact pilot coefficient with a chosen rotation onto the neutral field and evolving this state by the original nonlinear recurrence.

## Observables and tests

The neutral observer center is the circular center of the energy density, using the same discrete energy diagnostic for target and forecast. We interpolate the carrier value and the negative fixed-site velocity divided by $\sqrt{1.3}$ as two phase quadratures. For the tag we take the second Fourier coefficient across the five copies, interpolate along W and form a cell-weighted projection across five neighboring X sites. Both are evaluated at the neutral center with $y=0$. Receiver implementation is in spatial.cu. The target trajectories retain a separate neutral center history for consistency checks.

For tag readout multiply the measured coefficient by the conjugated prediction and classify the nearest multiple of $\pi/4$. The true symbol enters only afterward. The tested k are 1, 2, 5 and 6. Requiring four correct classes is weaker than testing the full alphabet. We report fine phase directly against known k without any fitted offset. The [protocol](protocol.md) fixes its thresholds.

Clock tests use different information. Unwrap the two phases and subtract their respective values at writing. This removes the unknown constant symbol phase. The resulting time series give maximum accumulated mismatch, relative mean slope error, and the largest discrepancy between the 501 local 20-unit slope estimates. The local discrepancy uses the observed full mean rate as its denominator. This is a test of forecast tracking, distinct from requiring a physical oscillator to have constant angular velocity. Every phase step must be below $0.9\pi$, carrier magnitudes must reach 0.2 throughout, and tag magnitudes must meet the original protocol thresholds. All reported setting counts require every tested symbol in that setting to pass.

The scalar comparator uses the old neutral rest trace, a first-order oscillator there and a projected dispersion relation from the graph, following [the earlier method](../../round63/clock/methods.md). It needs a prewrite neutral speed derived from the last 30 units. Its carrier forecast has constant slope. Its tag phase uses the full varying scalar reference. Here both local and mean rates use that same reference. The earlier experiment used a separate calibration for its full-duration mean slope test. The two experiments therefore have different mean-rate endpoints.

## Computation

A full spatial forecast evolves two fields of 187,500,000 real values for 770 or 850 updates each. That is 288.75 or 318.75 billion site updates per setting, plus energy-center reductions and initialization. The four core double-precision slices occupy 6,000,000,000 bytes. The actual implementation allocates two more slices for writing, three spatial arrays of complex doubles and reduction storage, totaling about 10.81 GB. A scalar forecast reuses two 901-step complex sequences for all settings plus dispersion calculations and interpolation. The prewrite center input still has to come from measurement or simulation. Neither the nominal boost parameters nor the full launch profiles are inferred by the spatial method. The computational comparison excludes the cost of generating the physical target data.

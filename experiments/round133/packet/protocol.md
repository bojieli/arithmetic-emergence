# R133 matched packet test of two scalar densities

The earlier uniform-mode calculation in R129/active predicts two different relationships between phase, momentum and applied field. We will test localized packets with the identical launch and applied ordinary field for each density. The primary question is whether the scalar one/four density produces a common fractional shift for moving clocks while losing the common momentum transfer per unit energy predicted by the full density. No driven responses have been acquired before this protocol.

## Common field equation

Use exactly the affine R129 law in the invariant sector independent of visible y. Preserve the full five counters and their y shifts, and localize in X and W. Use $u=d/\epsilon$, $n=1/\epsilon$, $K=K_0/n^2$, $H=1+K_0-K$, $K_0=0.20890894205034952$, $L=K L_1+H L_5$, $T=1-L/[12(1+K_0)]$. Denote the counter mean by P, its complement by Q, $S=TPu$, $v=Qu+S$ and $b=S/\sqrt{1+S^2}$. The base acceleration is $f_t u-Lu$, with the period-four affine coefficients of R129. The interaction and restoring acceleration in these scaled variables is

$$
 0.001\left(TP[b'(S)M_D(v)]+(Q+TP)B_D(b,v)\right)-n^{-4}TP(S^5).
$$

Each incident edge contributes half its weighted squared difference to $M_D$ and its weighted difference multiplied by the sum of endpoint b values to $B_D$. Compare $D=K(0.8L_1+0.2L_4)$ with $D=L$ throughout. Both use the same bare propagation and filtering. The recurrence uses a microscopic factor 0.04. The macroscopic tick and lattice spacing are $0.2/n$.

Externally maintain a weak ordinary field in the absence of probes, $Pu=e_t F(X)$ where $e_t$ is the period-four unit-mean soft mode and $F(X)=a(\cos kX+\sin kX)$ with $a=0,\pm0.01$ and $k=2\pi/120$. This has zero spatial mean and nonzero value and gradient at the packet. Compute the required external drive by subtracting the exact acceleration of this known background at every tick. Recalculate it for each density to impose the same field without probes. Keep all wave backreaction on the deviation from that background. No packet-dependent external correction is allowed. This tests a prescribed field and does not establish a free source. Report the maximum absolute mean deviation and a pointwise bound $|Pu|+|Z_1|+|Z_2|$ over all sites and ticks, also in unscaled coordinates. Exceeding 0.1 in normalized field counts as failing the weak-field condition. Verify the force separately against a full real five-counter calculation.

## Matched clocks and controls

Launch both angular harmonics simultaneously in the lowest transverse cells on a periodic visible 120 by 160 region. Use Gaussian width 12, individual peak amplitudes 0.01 and independently computed previous slices. Measure through $t=25.6$ every 0.8 time units. The velocity target is a fraction of the finite-spacing soft neutral speed. Solve independently for each launch wave number by computing the circular W center slope of an unforced linear packet in a Fourier and five-site Bloch decomposition, with 18 offsets and a 22-offset check. These parameters are frozen in schedule.json and unchanged between densities. Require the measured interacting no-drive speed to be within 0.001 absolute of target in each primary case. Record all cases even if the speed check fails.

Use $n=2,4,8$ and fractions 0, .5, .68 and .8 at each size. At $n=4$ and fraction .68 separately reverse the gradient preserving the offset, halve field amplitude, reduce both wave amplitudes fivefold, narrow the width to 8, and reverse the launch velocity. Repeat the rest, .68 and .8 cases at $n=16$ as resources allow. Complete all three primary sizes and controls first and keep any complete finer trials. A schedule cut short by the machine deadline must be reported. Cases at different spacings hold macroscopic width, duration and box fixed. No conclusion of an infinite-time or infinite-volume limit follows.

## Predictions and decisions

At each readout use the no-drive action distribution of each component to average $F(X)$ and its analytic derivative on the positive-source branch. Integrate both by trapezoids, giving $I$ and $G$. For each wave measure the negative phase of its broad Gaussian cell projection on the fixed path $W=v t$, demodulated by its launch wave number. Use opposite drives to define the signed phase excess $\delta\theta$. The no-drive detector's unwrapped slope is $\nu$. The translation derivative is the skew-adjoint centered stride-five X difference divided by twice its physical stride. Measure the half-difference $\delta p$ of translation momentum divided by initial action. Set

$$
 R_{\mathrm{clock}}=-\delta\theta/(\nu I),\qquad
 R_{\mathrm{impulse}}=\delta p/(\Omega G).
$$

Here $\Omega$ is the unperturbed carrier frequency. Both coefficients should be positive. The finite monochromatic prediction uses R129's uniform-response ratio $R$ without fitting, giving $\delta\theta=-R\Omega I$ and $\delta p=R\Omega G$. Compare both densities to these predictions. Require every primary sign and a worst error within 15% in both responses for quantitative finite-wave transfer. Compare to the simple limiting laws with $g=0.001\,\overline{e^3}/\overline{e^2}$ and $s=1-\beta^2$.

* The one/four density predicts $R_{\mathrm{clock}}=g$, $R_{\mathrm{impulse}}=gs$.
* The full density predicts $R_{\mathrm{clock}}=g/s$, $R_{\mathrm{impulse}}=g$.

Use 10% worst relative error on both coefficients at $n=8$ for the low-band limiting test. Report the difference from the rival law, and assess both stationary and moving cases. Relative prediction errors divide by the measurement. A common clock factor alone is insufficient to support a common impulse. Report absolute shifts, matched-speed errors, signal minima, action drift, centroid bends, gradient reflection, amplitude controls and finite-spacing effects. A detector below 10% of launch magnitude, phase excess above 0.2 radians or any nonfinite value counts as a readout failure. The primary geometry has no visible y dependence and is a slab in three dimensions. The specified affine dynamics and the constructed drive are assumptions.

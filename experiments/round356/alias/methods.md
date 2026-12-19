# Why a temporal alias changes the energy test

## A discrete time distinction

Use the driven diagonal ring, update rule and band quadratic Q in [R343](../../round343/transfer/methods.md). The sign of a spatial index specifies spatial phase. The sign of a temporal frequency is an independent choice. We use a positive temporal branch at signed spatial indices

$$
r=-k,\qquad s=k+q,\qquad t=-q.
$$

Their spatial indices sum to zero. The three positive angles advanced per four-tick period can sum to D close to one full turn. In a recurrence, phases that differ by a whole turn per period are identical at the sampling times. A nonlinear product then adds coherently across periods even with all three angles positive. The four ticks within the period determine whether the net forcing survives.

By contrast the pair product in [R343](../../round343/transfer/protocol.md) combines one positive and one conjugate temporal factor. Its near-resonance has signed angle sum close to zero. Both cases obey the same spatial addition rule.

## Predicting the work

Write $x_i$ for the complex coefficient of a positive temporal wave and $V_{i,j}$ for its free current-slice profile at tick j of a period starting from one with predecessor ratio $p_i$. The triad's contribution to the cubic term in the site-average interaction potential at period m and tick j is

$$
-2\gamma K\,\operatorname{Re}
\big[x_r x_s x_t V_{r,j}V_{s,j}V_{t,j} e^{-imD}\big],\qquad
K=T_rT_sT_t(L_r+L_s+L_t).
$$

The factor two includes the conjugate triad. The first-order kick identity in [the generator calculation](../../round343/transfer/micromotion.md) gives the change of an individual free energy by differentiating only that mode along its free motion. For i in the triad this derivative replaces $x_i$ by $-i\theta_i x_i$. Summing over P periods gives, to degree three in the launch amplitudes,

$$
\begin{aligned}
\Delta Q_i &= \theta_i\,\Delta I,\\
\Delta I &= \frac{n^2\gamma K}{2}\operatorname{Im}
\left[x_rx_sx_t
  \left(\sum_{j=0}^{3} V_{r,j}V_{s,j}V_{t,j}\right)
  \left(\sum_{m=0}^{P-1}e^{-imD}\right)\right].
\end{aligned}
$$

Thus the three action changes $\Delta Q_i/\theta_i$ are equal for each interaction individually. This is a wave action relation at leading order. It does not require quantization. The total free change from that interaction is $D\Delta I$. In the present experiment D is nearly $2\pi$, so all three free energies can increase together. Reversing any one amplitude reverses the sign. Contributions from the five pairs add at this order.

In an unmodulated rule the tick profiles at these modes are $V_{i,j}=e^{-ij\theta_i/4}$. The sum of tick products vanishes at $D=2\pi$ even if the sum over periods grows as P. This cancellation depends on the uniform tick rule. In the driven setting the profiles differ and the product generally has a surviving component. This is the mechanism of the [R247 obstruction](../../round247/resonance/report.md).

## Two independent computations

The code forecast.py propagates the one-period quadratic forcing of each spatial output from zero and projects it to temporal branches. It enumerates the input pairs whose signed spatial sum lands on a launch label. There are fifteen contributions, three per triad. It adds each for P periods using the finite geometric sum. For seeded waves the leading odd change comes from the interference of the initial amplitude with the predicted field. For an empty q the first nonzero energy is quartic and includes both temporal branches. The separate calculation action.py uses the analytic action identity above and no forced recurrence. Their predicted normalized signed work differs by at most $2.05\times10^{-18}$ over 256 aligned and randomized preparations. They share the dispersion and inputs.

As a secondary test, subtract $(2\pi/\theta_q)\Delta Q_q$ from the measured odd free change. The predicted difference in the main aligned launch is $5.35\times 10^{-13}$ of initial high free energy. The subtraction uses a large negative weight on the q energy. It is a consistency check for the selected interaction, and does not yield a positive energy. At finite amplitude, drift in the uniform component and other interactions can alter this relation. The experiment tests measured changes of the specified observables. It has no dynamical variable for the energy of the external modulation.

## Initial conditions and controls

The solver represents all positive spatial coefficients and their real-field conjugates. The initial lower and seed coefficients carry conjugated predecessor ratios, equivalent to the negative spatial labels r and t above. The rotating seed direction is fixed by the phase of the predicted empty q response in that temporal branch. All phases are then held fixed across comparisons. Each launch is simulated directly without filtering its evolution.

Odd work is half the difference of the changes from launch in the positive and negative seed runs. It removes phase-independent drift of the large carrier and uniform response. It can be positive even when both raw changes have equal sign. The protocol therefore tests both raw signs as well. Equal power means equal free quadratic of each input within a given frequency preparation. The interaction potential is recorded separately and may vary initially. Changing the drive requires a different free predecessor and slightly different amplitudes to preserve the initial high energy. The matched static control selects the neighboring labels by minimizing the static temporal mismatch of each pair. Labels are fixed before acquisition.

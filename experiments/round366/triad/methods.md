# Three mode test

Use the [same model](../../round343/transfer/methods.md) and [action calculation](../../round356/alias/methods.md) as in the preceding five-pair experiment. Energy Q is the free positive quadratic at the phase sampled once every four ticks. The measurement changes only the prepared field. The two controls with changed force or changed drive are evaluated separately.

For a triad let the positive spatial indices of the three waves be k, k+q and q and let their temporal orientations be e,+1,e. A real wave also has a conjugate at the opposite signed spatial and temporal indices. Therefore the product with signed spatial labels −k,k+q,−q has zero spatial sum and signed temporal angles

$$
\alpha=-e\theta_k,\quad \beta=\theta_{k+q},\quad \chi=-e\theta_q.
$$

Each θ is the positive angle of the free four-step transfer matrix at its index. Let $D=\alpha+\beta+\chi$. For e negative the selected triads have D near $2\pi$. For e positive their D is near zero. In both cases the product nearly repeats after a period. In the folded cases all three signed angles are positive. In ordinary cases two are negative. The target index and magnitude of temporal frequency are matched in two pairs of cases. Changing e reverses the physical direction of the q wave, and the other input labels and amplitudes can also differ. This is a comparison of distinct interactions at common target labels.

The leading signed free work is

$$
(\Delta Q_k,\Delta Q_{k+q},\Delta Q_q)=(\alpha,\beta,\chi)\Delta I.
$$

For P periods, using the free current-slice profiles $V_{i,j}$ for the three signed angles, the calculation is

$$
\Delta I=\frac{n^2\gamma K}{2}
\operatorname{Im}\left[
\bar A B\bar C\sum_{j=0}^3 V_{1,j}V_{2,j}V_{3,j}\sum_{m=0}^{P-1} e^{-imD}
\right],\qquad
K=T_kT_{k+q}T_q(L_k+L_{k+q}+L_q).
$$

A,B,C are the positive spatial amplitudes in k,k+q,q order. In the code all work and action values are divided by the same initial energy of the two base inputs. The phase of C is chosen to maximize positive work at q, and then varied. For this prediction the maximum corresponds to a sine extremum and a quarter turn gives zero. Measured work is obtained directly from paired energies, using half the difference in changes between opposite seed signs. This observable removes seed-independent background changes. No fit is used.

The ratio of total three-mode work to the measured q work divided by χ is therefore predicted to be D to leading order. The same statement about all modes holds to this order because an initially empty spatial mode has no linear amplitude with which to form a cubic contribution to its energy. A small denominator can be unstable. The protocol excludes small predicted action for the ratio only. The action spread uses all tested phases, including the nominal zero, and divides by the predicted maximum action.

This relation is a leading interaction calculation for a prescribed drive. It is consistent with the quasi-frequency ambiguity of discrete evolution. Subtracting one turn times a signed action to reduce a single interaction's imbalance does not define a positive energy. Exact conservation at arbitrary amplitude or the dynamics of the drive are outside the experiment.

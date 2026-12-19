# Can clock readings distinguish geometric phase from directional delay?

In a simulated six-edge loop, two frequencies recovered the correct phase class in 11,997 of 12,000 trials with matched travel times across frequencies and a bounded directional delay. A channel-dependent delay created false phase detections in 88% of zero-phase trials. A third frequency exposed part of that failure.

## What the detector measures

Take two probes with the same geometric response and distinct angular frequencies. On each oriented edge from i to j the forward and reverse readings in radians are

$$
z_± = [ω(d ± (a+b_j-b_i)) ± φ + ε_±]_{2π}.
$$

Here d is reciprocal travel time, a is directional delay, b is a static clock offset, and φ is the oriented phase acquired on that edge. Brackets reduce angles to the principal interval. Sum forward minus reverse readings around the loop, then wrap again. Clock offsets telescope and reciprocal travel times cancel. Only the circulation of directional delays survives alongside the geometric phase and noise.

$$
y(ω)=[ω Δ+G+η]_{2π}, \quad Δ=2\sum a, \quad G=2\sum φ.
$$

For a synthetic 12-sector loop with $\sum φ=2πA/12$, the instrument can resolve at most A modulo six. Adding six leaves every loop difference unchanged. The test uses these aggregate observations exclusively. It assumes a common phase response at both frequencies. Distinct rotor harmonics can have different geometric couplings. For known couplings q the unwrapped inverse has full rank only if $ω_0 q_1-ω_1 q_0≠0$. A response proportional to frequency is indistinguishable from a delay.

## Exact ambiguity

At frequency one, any G can be absorbed into Δ. With uniform delay on $[-π,π]$ the observed phase is uniform for every A. Balanced classes therefore give any single-reading classifier exactly one chance in six in expectation. For a second frequency w above one, estimate

$$
\hat Δ=[y(w)-y(1)]_{2π}/(w-1), \qquad \hat G=[y(1)-\hat Δ]_{2π}.
$$

Every shift of Δ by $2πn/(w-1)$ accompanied by the opposite shift of G preserves the pair of readings for integer n. At w equal to 1.4, A equal to three with delay $-5π/2$ matches A equal to zero with delay $5π/2$ exactly. A prior bound on delay can exclude one of these solutions.

## Numerical checks

Each setting reuses 12,000 trials with balanced A from zero through eleven or a zero-phase control. Static offsets are uniform within ±100, d is uniform from four to six, and centered random edge perturbations preserve the target loop sums. Each directed phase receives independent Gaussian noise before wrapping. The noise levels are illustrative. Units are dimensionless. The simulator checks the summed observation identity to within $10^{-11}$ rad and verifies the exact alias.

At edge standard deviation 0.01 rad and delay uniform within ±π, the one-frequency zero-delay classifier scored 16.14%. The pair 1 and 1.1 scored 68.73%. The pair 1 and 1.4 scored 99.975%. This improvement follows from noise propagation. Before branch errors or angle wrapping, the predicted standard deviations for delay and G are $\sqrt{24}σ/(w-1)$ and $\sqrt{12(1+w^2)}σ/(w-1)$. For the wider pair they were 0.1225 and 0.1490, compared with observed root mean square errors 0.1229 and 0.1496.

At noise 0.03 rad the wider pair scored 75.55%. At 0.01 rad with delays uniform within ±12, it scored 65.18% because 34.81% landed on the wrong delay branch. Increasing frequency separation improves local precision while narrowing the unambiguous delay interval.

## Independent frequency check

A second-channel excess delay of 0.2 biases G by −0.7 rad for the wider pair. With A fixed at zero and noise 0.01 rad, false nonzero classifications increased from 0.025% to 88%. A third probe at 1.2 with the original travel time checks the interpolated phase against an independent reading. Its wrapped residual has local standard deviation $\sqrt{18}σ$. A three-standard-deviation threshold flagged 0.275% of matched controls and 61.81% of mismatched trials. This is the fraction flagged among all trials in each setting. The midpoint also distinguishes the exact alias above by π but remains insensitive to even branch shifts. Any systematic error affine in frequency can still fit all three readings.

These data test identification under a specified observation model. Inferring geometric phase in the underlying dynamics requires separate evidence for common coupling and delay across probes. No gravitational or relativistic dynamics were simulated.

Run python3 run.py to regenerate results.json. The field midpoint_flagged uses −1 when the midpoint check is omitted.

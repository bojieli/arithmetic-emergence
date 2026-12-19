# Joint recovery of coupling and winding

For the round 23 clock, a matched uniform spectral line determines the magnitude of the harmonic. Even then, **all integer-length opposite-direction returns together can leave the coupling ambiguous**. One additional half-integer length removes that ambiguity in the range tested here.

## Two complementary measurements

Use mesh spacing $1/n$, internal period $p=12n^2$, and write
$$
J_r=n^2\sin(2\pi r/p),\quad C_r=4n^4\sin^2(\pi r/p),\quad T_r(\rho)=n\arctan(\rho J_r/n).
$$
For a counterpropagating pair of localized pulses the predicted return difference is $-2LT_r(\rho)$ modulo $2\pi$. This is the circuit approximation of round 23. It assumes similar local evolution along the opposite paths. Any pair with the same $\rho J_r$ gives the same predictions at every length.

Independently, prepare an axial plane wave of unit amplitude in the original periodic field and keep the two transverse Gaussian directions of round 23. Its logarithmic term is constant. Substitution gives
$$
\omega_r^2(k)=1+2\alpha+C_r+4n^2\sin^2(k/(2n))+2\rho J_r n\sin(k/n).
$$
Here k refers to the original spatial phase, before rephasing the hopping. The uniform mode may have nonzero group velocity. Compare its squared frequency to that of a matched neutral uniform mode. The difference $C_r$ cancels the common floor and the coupling. This procedure requires preparation in the same unknown harmonic as the pulse and an independent neutral reference. It also requires a known internal stiffness. Unknown harmonic-dependent floors can destroy the inference.

The function $C_r$ is strictly increasing for $0\le r\le p/2$ and is unchanged by inversion. For a known nonnegative branch the exact inverse is $r=(p/\pi)\arcsin[\sqrt{C_r}/(2n^2)]$. In noise we use the nearest predicted line. Within the tested range from 0 through 11 at $n=16$, an absolute error below 0.137 in the squared-frequency difference guarantees the correct label by the minimum separation. The joint trials use the prior $1\le r\le11$. At $r=0$ and at the half-period, $J_r=0$ and these observables cannot recover the coupling. Allowing both signs of winding and both signs of coupling leaves the symmetry $(r,\rho)\mapsto(-r,-\rho)$.

## A residual ambiguity and its removal

At fixed r the possible T values lie in an interval I determined by the coupling prior. For commensurate circumferences write $L_j=g m_j$ with integer $m_j$ of gcd one. Two T values give the same phases exactly when their difference belongs to $(\pi/g)\mathbb Z$. Indeed the phase equality requires $L_j\Delta T/\pi$ integral for every j, and a Bézout combination removes the $m_j$. For a closed interval the inverse is unique throughout I precisely when its width is strictly below $\pi/g$. Then $\rho=n\tan(T/n)/J_r$.

For $n=16$, $1\le r\le11$ and $0\le\rho\le1$, T lies between 0 and 5.528094. Lengths 25, 27 and 28 give period $\pi$. With $r=11$ the two couplings 0.84 and 0.2710763657622265 agree on all integer lengths and on the uniform spectrum. Adding 27.5 gives period $2\pi$ and separates the example by exactly $\pi$ in return phase. The extra ring has 440 sites.

Alternatively, opposite plane-wave momenta with $\sin(k/n)\ne0$ give $(\omega_r^2(k)-\omega_r^2(-k))/(4n\sin(k/n))=\rho J_r$. This bypasses the ring ambiguity if a calibrated momentum preparation is available. These two plane waves and the uniform reference are distinct interventions.

## Checks and noisy recovery

The decoder first selects the nearest spectral line, then fits the continuous coupling by minimizing the sum of squared wrapped phase errors. The code partitions I at every wrapping discontinuity and minimizes a quadratic on each resulting interval. Ties favor the lower T. The tested prior is $[0,1]$ except where specified. A joint success requires the correct label and absolute coupling error below 0.005.

**Earlier field records.** The script embeds only the differences between first-return phases in round23/decode/results.json for $n=16$, lengths 25, 27, 28 and labels 1 through 11. The true coupling was 0.5. For this test use the narrower prior $[0.35,0.65]$, whose maximum T width is 1.673 or less. Supplementing those recorded phases with synthetic exact spectra gave 11 of 11 joint successes and maximum coupling error 0.00001447. With independent Gaussian errors of standard deviation 0.05 radians per phase and 0.05 in the squared-frequency difference, 275 of 275 succeeded. At 0.2 in each corresponding unit the count fell to 214. This reuses earlier pulse simulations. It does not independently simulate the spectral preparation.

**Off-calibration control.** Generate phases and lines directly from the formulas at true couplings 0.495 and 0.505 using all four lengths. The fixed decoder assumes 0.5 and uses phases alone. The joint decoder receives the additional line. The difference in information matters when comparing their scores.

|Noise in respective units|Fixed decoder correct labels|Joint successes|Maximum absolute coupling error|
|---|---:|---:|---:|
|0|10 / 22|22 / 22|below $10^{-14}$|
|0.05|254 / 550|550 / 550|0.00175|
|0.2|254 / 550|452 / 550|0.497|

Adding 0.22 and 0.84 to the tested couplings, the noiseless joint score was 40 of 44 on integer lengths and 44 of 44 with the extra ring. A tie convention affects the former score. In the four-length sweep at noise 0.2 the median absolute error was only 0.000583 but the maximum reached 0.673. Occasional wrong phase branches dominate the risk. These are seeded synthetic errors, with 25 repetitions per noisy configuration. They do not bound unknown pulse-shape biases.

Run python3 run.py to regenerate results.json. The script also applies the original complex stencil to 144 plane waves at sampled momenta 0 and ±1 on the infinite axial lattice, with largest squared-frequency discrepancy below $1.43\times10^{-11}$.

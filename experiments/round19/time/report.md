# Can several phase readings tell us how much time elapsed?

A clock that reports only its phase loses count of complete turns. We gave an observer two snapshots of several oscillations and a ceiling on elapsed time. In a window spanning 100,000 turns of the slowest clock, two frequencies gave the correct cycle in 5 of 4,096 trials. Four frequencies raised this to 4,014 of 4,096, or 98.00 percent. This experiment assumes a known law of phase evolution and a calibrated reference rate. It tests how well those clocks encode an elapsed interval.

## Synthetic readings

Use the continuum rest frequencies of the linear rotor from round 18,

$$
\omega_r=\sqrt{1+(2\pi r/12)^2},\qquad r=0,1,2,3 .
$$

These are linear modes, each read independently with a known harmonic label. They differ from the localized nonlinear clocks. For each trial, draw an unobserved interval t uniformly on $[0,2\pi N]$. The observer knows N and gets only the signed difference of the endpoint phases modulo one turn, $y_r=\mathrm{wrap}(\omega_r t+\epsilon_r)$. Each error is independent Gaussian with standard deviation σ in radians on the phase difference. This idealization omits decoherence, frequency drift and the need to distinguish simultaneous modes. The model supplies the order of the two events. There are no intermediate timestamps or turn counters.

Recover t by minimizing $\sum_r\mathrm{wrap}(y_r-\omega_r t)^2$ in the window. A hit means absolute error less than π time units, half a reference cycle. We also report absolute errors and the root mean square conditional on a hit. For σ = 0.01 the four-clock conditional error is about 0.0036 units, close to the local linear estimate $\sigma/\sqrt{\sum_r\omega_r^2}$. This local precision does not bound errors from a wrong cycle.

| N in reference turns | Two clocks | Three clocks | Four clocks | Four at σ = 0.03 |
|---:|---:|---:|---:|---:|
| 10 | 100% | 100% | 100% | 100% |
| 100 | 92.70% | 100% | 100% | 100% |
| 1,000 | 15.50% | 100% | 100% | 100% |
| 10,000 | 1.81% | 90.60% | 100% | 97.71% |
| 100,000 | 0.12% | 26.32% | 98.00% | 44.78% |

Each column takes the first two, three or four listed frequencies. Each entry uses 4,096 trials with the same pseudorandom uniforms and standardized noise across conditions. The maximum binomial standard error of an individual estimated proportion is 0.78 percentage points. A perfect observed score does not imply guaranteed recovery.

## Two sources of ambiguity

Noiseless readings at two frequencies determine a unique elapsed time on the real line. Any exact alias would require a shift of $2\pi n$ and simultaneous integrality of $n\sqrt{1+\pi^2/36}$, which for a nonzero integer n would make π² rational. Conversely the control frequencies 1, 2, 3, 4 repeat exactly after $2\pi$. For that control, with a uniform N-cycle window and perfect readings, the chance of picking the right cycle is $1/N$.

With finite precision, even the first system has near repeats. Partition the phase cube of the last $m-1$ clocks into $J^{m-1}$ equal boxes. Among the first $J^{m-1}+1$ integer turns of clock zero, two samples must occupy one box. Their difference is at least a full turn yet each of the other phases differs by at most $2\pi/J$. Thus fixed noise eventually obscures some distinct intervals, even without an exact period. A direct search for the four clocks at N = 100,000 finds a separation of 595,312.96658 time units with combined phase distance just 0.0203574 radians. At that horizon the 82 incorrect four-clock estimates at σ = 0.01 include errors exceeding 595,000 units.

Calibration also matters. At N = 10,000 we increased only the fastest actual frequency by one part per million, keeping the decoder fixed. Four clocks at σ = 0.01 then scored 95.02 percent, down from 100 percent. If every rate is known up to a common scale only, multiplying all rates by c and dividing all intervals by c preserves the entire observation. A physical time unit or another absolute standard would be needed to break this symmetry. A clock cannot determine from phase alone whether a shorter interval or a common slowdown caused it to accumulate fewer cycles.

## Decoder and checks

Each trial produced a candidate with residual norm below 0.4 radians. Any better solution must be within 0.4 time units of some anchor $a_n=y_0+2\pi n$ with $n=0,\dots,N$. Its wrapped residual at that anchor in channel r cannot exceed $0.4(1+\omega_r)$. These bounds are far below π, so the minimizing unwrapping is fixed at the anchor. For $z_r=\mathrm{wrap}(y_r-\omega_r a_n)$ the best shift is $\sum_r \omega_r z_r/\sum_r\omega_r^2$ clipped to $[-a_n,2\pi N-a_n]$. The code accepts a candidate only if its unwrapped squared norm improves on the current bound. Any accepted candidate necessarily remains in this unambiguous branch.

The decoder sorts the second channel's predicted phases, visits candidates by increasing circular separation and stops once that separation alone exceeds $(1+\omega_1)$ times the best norm. An independent search over every interval between wrap discontinuities checked the optimal objective to $10^{-10}$ in the first 12 trials of every setting with N at most 1,000. The separate near-repeat scan compares positive time differences from π up to $2\pi N$ and stores minima only when below 0.4 radians. Run python3 run.py with a C++17 compiler. The seed is 892131. All outputs are synthetic and dimensionless.

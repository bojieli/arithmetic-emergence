# Which period can noisy phase measurements reveal?

The rectangle phase in a single hidden harmonic k measures the ratio k/p. For instance, period 12 in mode 4 and period 3 in mode 1 give identical phases on every integer area. Increasing the number of loops or repeating the measurement cannot separate these hypotheses.

## Exact identifiability

Let the measured unit-area phase in cycles be k/p modulo one. Its reduced denominator is $d=p/\gcd(p,k)$. With multiple modes, the least common multiple of these denominators is $p/\gcd(p,k_1,\ldots,k_s)$ by prime factorization. It gives the smallest compatible positive period. Here a constant phase is assigned denominator one. True periods in our sample range from 2 through 64, so reporting one counts as a miss. The recovery rates describe this estimator, with no claim of optimal classification under a finite prior.

If the two prepared modes are adjacent, the common divisor is one even if the pair wraps around zero. With independent uniformly random modes there is no such guarantee. Averaging over integer periods uniformly from 2 to 64 and uniform modes including zero, exact enumeration gives recovery probabilities of 60.54% for one mode, 83.02% for two independent modes and 100% for adjacent modes. Repeating an identical mode leaves the exact ambiguity unchanged. Preparing neighboring harmonics requires additional control. There is no demonstration that a blind observer could prepare them from unlabelled edges.

## Noisy experiment

Use ten nearly square rectangles with areas $2^j$ for j from 0 through 9. Each phase receives independent centered Gaussian noise before wrapping. Start with the first reading in cycles. For each subsequent observation y choose the lift $(y+n)/2^j$ nearest the previous estimate, with integer n. Round the final result modulo one to the closest reduced fraction with denominator at most 64, including both endpoints. Thus the observer knows a period bound and the phase law.

For a worst-case check, suppose all ten errors are smaller than 0.3989 radians in magnitude. Each next lift is unambiguous since twice the previous error plus the next one has magnitude below π. After division by 512 the final error in cycles is below half the minimum separation $1/(64\cdot63)$ of distinct allowed fractions. This proves exact recovery of the reduced denominator under the bound. The Gaussian runs allow larger errors.

We reused the same 20,000 simulated trials across noise levels. Two-mode and repeated-mode comparisons each cost twenty readings. At standard deviation 0.2 radians, repeating the same mode and circularly averaging gave 12,084 correct periods (60.42%). Two independent modes gave 16,623 (83.12%). Two adjacent modes gave 19,968 (99.84%). Subtracting their phases before decoding gave 19,608 (98.04%) because differencing also combines the noise. At 0.4 radians the two adjacent decoding methods gave 95.54% and 79.03%, respectively. Rates are rounded and depend on the sampling distribution. The one-mode ten-reading baseline had 18 reduced-denominator errors at 0.2 radians even though 7,933 full periods were missed.

Noise is independent of loop area in this experiment. The model omits cumulative propagation error, leakage between modes and finite coherence. The results concern synthetic phases and do not establish laboratory feasibility. Run python3 run.py to regenerate results.json.

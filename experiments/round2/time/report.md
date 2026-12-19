# Time from a random causal order

Can causal order predict ratios of elapsed time without regular layers? Start in an explicitly given flat spacetime with one spatial dimension. Use null coordinates u and v between 0 and 1 with squared proper interval du dv. Draw N independent uniform events. An event precedes another if both coordinates increase. Use the full interval as a unit of duration. For each subinterval, predict its duration by the longest interior chain divided by that of the full interval. A second estimator takes the square root of the fraction of events in the subinterval, assuming two spacetime dimensions and uniform sampling per volume. Interval membership and endpoints are supplied. No physical seconds are inferred.

The code computes chain length by sorting u then finding a longest increasing subsequence of v. This is an efficient evaluation of an order invariant. It agrees with explicit predecessor recursion on 30 small cases. [Causal set background](https://arxiv.org/abs/0909.4771) discusses the relation between chain length and time. Our samples condition on the total count. For a window of area p its count is binomial with variance Np(1-p). The count estimate of duration converges directly by the law of large numbers.

We drew 128 independent sets per size. Four windows use u between a and b and v between 0 and c. The triples are (0,.25,1), (0,.5,.5), (.75,1,1), (0,.25,.25). The first three have equal true duration despite distinct shapes or positions. For each draw both predictions use the same set and all four estimates are dependent. The JSON reports mean estimate divided by truth, its Monte Carlo standard error, and root mean squared relative error.

On the first interval, increasing N from 256 to 16,384 lowered the chain error from 15.22% to 3.95% and the counting error from 5.56% to 0.75%. Across all four windows final chain errors were 2.50–5.54%.

## Exact ambiguity

Map every event and endpoint by U = (u+u²)/2, V = v. Interpret these new positions in a second flat metric dU dV. The map preserves all comparisons, subsets, and the full duration. The very same order data now give different target durations. For the first window 0.5 becomes sqrt(5/32), approximately 0.3953. Chain error at maximum density is 24.51% relative to that alternative truth. The mapped events are no longer uniformly sampled per physical volume. The two scenarios can be distinguished if uniform sampling is known independently. Without that assumption even a perfect causal order and a single calibrated clock fail to determine these elapsed times.

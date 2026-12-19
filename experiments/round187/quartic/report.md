# One further perturbative order repairs the first failures, then reaches a new limit

The next-order calculation adds charged reaction to the neutral emission density, the mean-field bond contribution, saturation of the received field and the change in the current operator. No response coefficients were fitted. At γ=.128 it removes all four previously observed pointwise failures. Worst impulse error falls from 2.7003% to .003071%. Median relative errors improve by factors of 3004, 2757 and 3667 for impulse, displacement and gradient respectively, exceeding the tenfold prediction.

The stronger couplings were held out. At .256 the leading approximation has 16 pointwise errors beyond .5% among 144 predictions. The added terms remove all 16, with worst impulse error .0537%. At .512 the leading estimate fails 86 times, and the added terms leave one failure. No signs disagree. The worst next-order error on the fixed peak scale across all three observables is .0347% at this strongest coupling.

The residual pointwise failure occurs for q=−.055, d=−27 under the full interaction at .512. The leading prediction is −6.07102×10⁻⁶, the next is −3.45092×10⁻⁶, and the real-field solver yields −3.40397×10⁻⁶. Relative to each estimate the errors are 43.93% and 1.3605%. The residual is .0241% of the leading peak. This disagreement is small on the scale of a full trace and significant for a weak local response.

The independently recomputed leading terms agree with R162 within 4.17×10⁻¹⁶ of peak, charge-coefficient leakage is below 1.17×10⁻¹⁸, and centroid-current residual is below 9.76×10⁻¹⁸. No excursion interrupted the simulated cases. The fixed-time approximation has identifiable limits. Convergence for arbitrary couplings or propagation times does not follow.

Run `sh replay.sh` for a Python 3 standard-library replay of the frozen coefficients and all scores. Input reference.json is a copy of R162 results.json. The production CUDA solver is separate.

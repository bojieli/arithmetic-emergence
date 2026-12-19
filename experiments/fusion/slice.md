# A sharp control experiment with a fixed multiplier

On the hard slice $b=r$ at $q=2r+1$, reveal the multiplier in advance. Even with this advantage the best signed score is
$$
p(2F-1)\le 2^{1-r}.
$$
This follows by the same coherence averaging used in the finite-copy bound. The only two occupied frequencies with directed difference r modulo q are 0 and r. Both have probability $2^{-r}$. Projection onto those endpoints followed by mapping them to the computational basis attains the bound exactly. Randomly thinning successes or retaining a random fraction of failures as maximally mixed answers gives the full optimal conditional fidelity $(1+\min(1,2^{1-r}/p))/2$ at any chosen acceptance probability. The projection can also be implemented by the fanout circuit described in the phase-addition experiment.

This gives two operationally different controls for q=11. With the multiplier known the exact acceptance can be $1/16$. Requiring one device to be exact over the full grid lowers the allowable hard-slice rate to about $0.00008142$. The lower figure uses exactness on **other** inputs. The larger signed-score limit remains valid under arbitrary processing errors at the specified input resource. A device that beats the first small probability by occasionally returning wrong answers need not violate quantum mechanics. A signed score exceeding $1/16$ after accounting for sampling uncertainty and calibration requires checking the experimental assumptions.

For 100,000 independent hard-arm trials, use a one-sided 1% Hoeffding threshold $1/16+\sqrt{2\log(100)/100000}$, approximately 0.07210, plus a separately justified systematic margin. The score is +1 for an accepted projection pass, −1 for an accepted failure and zero for rejection. This test assumes trusted preparation and verification. Under independent trials it also tolerates drift in the processor if each trial obeys the same bound. It is intentionally conservative.

# What one local reading history can calibrate before a return

**The first two updates at the source determined two unknown parameters well enough to recognize the wrap and period from later readings.** Each of two clean draws accepted all 34 candidate graphs correctly and rejected all 16 excluded graphs. With a fixed nominal calibration the same test rejected every candidate. With independent measurement noise of standard deviation $10^{-10}$, the calibrated detector also rejected every candidate.

Two conditions are essential. The local equation fixes a force scale, and one observation is taken at every model update. An additional unknown global multiplier on the force makes the absolute step unidentifiable. We tested that ambiguity directly.

## Experiment

The geometry has periods 20 and 10 in x and y, a five-state counter z and an even axial period W. Advancing in y also shifts z by x. The axial identification either preserves x or adds ten. These two graphs differ in their closed walks but share the same local update near the source. Start with a single scalar displacement $h=.001$ at $(5,5,W/2,0)$, zero elsewhere and zero momentum. Observe that same scalar at launch and for 140 updates. Apply the full R205 nonlinear rule with γ=.032, $\epsilon=1/8$, $k=K\epsilon^2$, $J=1+K-k$ and $C=12(1+K)$. Draw $K$ uniformly in [.17,.25] and the integration step $\Delta$ uniformly in [.02375,.02625] independently for each launch. The four carrier factors remain $(1,r,r,1)$ with the known value from tile.inc.

The library includes both identifications for every even W from 30 to 70 except 34,42,54,66. Unseen cases include those four internal gaps and 72,76,82,90. We generated two independent sets of 50 nonlinear trajectories. In the second set, the same independent standardized Gaussian errors were also applied at two different strengths to postlaunch measurements. Thus there are 100 trajectories and 200 readout records. The decoder received a shuffled file of scalar traces only. It produced a checksum of its predictions before opening the key. The protocols and keys are local, with no third-party custodian.

## Two local moments

The filter on either side of a bond can each span five axial steps and the bond can span four. The largest axial dependency radius in one update is therefore 14. Lift both launches to the infinite axial cover. Any initial copy encoding the identification is at least W axial steps away. Through tick two the dependency radius is at most 28, so the first two source readings are exactly independent of W and its wrap for this family. This statement holds for the nonlinear update. It need not hold for the third reading.

Write $y_i=u_i/u_0$ and let $a=\Delta^2k/\epsilon^2$ and $b=\Delta^2J/\epsilon^2$. For the free tangent, the first two diagonal moments of the scaled Laplacian are $H$ and $H^2+M$, with
$$
H=6(a+b),\qquad M=6a^2+8b^2.
$$
There are six distinct unit neighbors. The positive and negative y fifth steps coincide, including their counter shift. Their combined weight contributes $(2b)^2$ and the other four fifth neighbors give $4b^2$. With the initial half kick and the next two carrier factors both r,
$$
y_1=1-\frac{H}{2r},\qquad
y_2=y_1+\frac{y_1-1}{r}-H+\frac{H^2+M}{2r}.
$$
These equations first determine H and M. Put $S=H/6$ and $q=a/S$. The second equation below uses the small-q branch fixed by the parameter range.
$$
14q^2-16q+8=\frac{M}{S^2},\qquad
K=\frac{64q}{1-64q},\qquad
\Delta=\sqrt{\frac{S}{64(1+K)}}.
$$
The direct inversion ignores nonlinear forces. Two Newton updates use the actual two-tick response on a surrogate W=30 graph to remove that approximation. The autonomy of the first two readings makes the surrogate exact here, without consulting any later sample. Across the clean trials the direct moment inversion already gave maximum errors below $4.70\times10^{-7}$ in K and $4.75\times10^{-9}$ in $\Delta$. Newton refinement reduced these to below $3.52\times10^{-12}$ and $3.54\times10^{-14}$. It did not change a clean decision.

## Testing the later return

Use the same calibrated parameters for every candidate. The decoder compares ticks 3 through 140 with the free return computed from the graph spectrum. The loss is the largest absolute discrepancy in normalized displacement. Accept the best candidate only if its loss is below $2\times10^{-6}$ and the next loss is more than $2\times10^{-6}$ larger. This is a fixed comparison of a known family. It does not enumerate arbitrary hidden graphs.

The spectrum can be evaluated independently of the nonlinear solver. Fourier transform in z, y and the translation by five in x, with labels $m=0,\ldots,4$, $p=0,\ldots,9$ and $j=0,\ldots,3$. Each unit transverse block is a five-site Hermitian ring. Its diagonal at x is $4-2\cos(2\pi(p/10+mx/5))$, hopping is −1 and its boundary angle is $2\pi j/4$. The transverse fifth part is scalar $4-2\cos(2\pi j/4)-2(-1)^p$. A straight axial wrap selects $e^{i\omega W}=1$ and the shifted one selects $e^{i\omega W}=(-1)^j$. Add the axial eigenvalues $2-2\cos\omega$ and $2-2\cos(5\omega)$ with their respective weights. Translations with the compensating counter shift act transitively, so the local diagonal of the free evolution polynomial equals its normalized trace. Advancing each mode and averaging gives the point return. A real-space double-cover calculation at nominal parameters agreed to $4.28\times10^{-15}$ or better on 5,922 coefficient comparisons across the 42 graphs with periods 30 through 70.

Across both clean draws, the maximum accepted loss was below $1.32\times10^{-7}$ and the smallest gap exceeded $3.83\times10^{-5}$. The smallest loss of an excluded case was $4.77\times10^{-6}$ to three significant figures, for W=66. A decoder using nominal $K=.20890894205034952$ and $\Delta=.025$ picked the right nearest candidate in just 5 of 34 in each draw and accepted none. These numbers include the predefined rejection rule.

## Where calibration fails

The normalized two-moment map strongly amplifies errors. Differentiating the closed-form inversion gives a median Euclidean gradient norm of 17,805 for K and 182 for $\Delta$ across the second draw. The launch normalization divides recorded scalar errors in u by .001. At raw σ=$10^{-12}$, predicted first-order RMS K error was $1.81\times10^{-5}$ and the observed moment error was $1.42\times10^{-5}$. At σ=$10^{-10}$ these rose to .00181 and .00142. The refined estimator accepted 31 of 34 candidates at the lower level and zero at the higher level. No unseen case was accepted. At both levels every in-library forced nearest choice was still right. This shows conservative loss-based rejection, with no reliable unconditional decision beyond the supplied family.

There is also an exact scale ambiguity. Let F be the complete force before multiplication by the step, including the nonlinear terms. In the zero-momentum experiment replace $\Delta$ by $\lambda\Delta$ and F by $F/\lambda^2$. Every momentum becomes $p/\lambda$ and every displacement stays the same by induction, including the half kick. We verified this at λ=2 for eight actual nonlinear launches across both wraps and four lengths. All 141 readings per launch matched bitwise. The prescribed family ties the two weights to one K through a fixed additive 1, with no independent overall force multiplier. This is what lets the measured step have a meaning in the chosen model units. These data cannot set their own absolute time standard.

## Replay

Run `sh replay.sh` to regenerate the spectral model, fit the stored shuffled traces, score predictions and rerun both independent checks. Run `sh replay.sh --fresh` to regenerate the nonlinear draws too. The code uses Python standard library and C++17 serially. Byte hashes refer to the original numerical environment. The initial design is in protocol.md. In summary.txt the fields after method and group are number of trials, accepted correct, accepted wrong, rejected, unguarded nearest correct, maximum parameter errors, median loss, maximum loss and minimum gap. The nominal, direct-moment and Newton methods are reported separately. verify.txt records the spectral comparison, exact rescaling, sensitivity and closest excluded cases.


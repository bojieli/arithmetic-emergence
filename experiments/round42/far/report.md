# Do distant probes forget the hidden preparation?

**A particular line of detectors retains a 13.5% difference in the normalized differential response. Across a full shell the relative difference goes to zero.** At distance 240 it is 0.0354% with equal detector weights and 0.00217% when weighted by the incident signal. The two hidden disturbances have identical local energy histories in isolation.

These percentages compare the nonlinear correction with itself. They do not describe the fractional change in the entire wave. This experiment concerns the first arriving front, which is extremely weak at large distance.

## Matched energy and a visible probe

Keep the round 38 explicit update
$$
u_{n+1}=1.72u_n-u_{n-1}+a A_G u_n+0.008 u_n\log |u_n|,\qquad a=0.04
$$
with the continuous value at zero. The six links are X, Y, W and their inverses. Y advances y and adds x to z modulo five. For large distances unwrap x, y and w, preserving the local rule. Equivalently use periods greater than twice the observation radius plus two, with x period divisible by five. The original finite graph has no arbitrarily distant shells.

With a zero previous slice, launch $\pm\epsilon S$ at the origin, where $S=(-1,0,-1,1,1)$ and $\epsilon=0.05$. The two hidden solutions alone are negatives of each other everywhere by oddness. Thus every sign-even local energy, including the two-slice diagnostic of round 39, is identical at every vertex and time in isolation. Co-launch a visible pulse $P=0.25$ on all five residues there. Both combined launches have the same initial amplitude multiset and energy summed over the fiber. The explicit rule has no assumed exact energy invariant.

At a base site $(x,y,w)$ of distance $d=|x|+|y|+|w|$, let $N$ count shortest paths. Let $p_j$ be the fraction ending at residue j from residue zero. At first arrival the field vector is
$$
u_d(i)=a^d NP(1\pm t_i),\qquad t_i=\frac{\epsilon}{P}\sum_j p_j S_{i-j}.
$$
The formula follows by adding shortest paths, since every preceding slice at that site is zero. This also gives identical first-front means and quadratic intensities under the two signs. Combined nonlinear potential energies can differ after mixing. No equal-energy claim is made for the subsequent interacting histories.

## Measurement

Write $m$ for the signed mean over residues. A sensor can subtract $1.72m_d-m_{d-1}+a\sum_{j\sim i}m_d(j)$ from $m_{d+1}$ and divide by $0.008m_d$. Subtracting $\log m_d$ then gives
$$
J_\pm=\langle(1\pm t)\log(1\pm t)\rangle.
$$
This removes geometric spreading and the uniform onsite response. To measure differential sensitivity to the visible probe, vary P at fixed hidden preparation. The reduction in the slope of the nonlinear term, divided by $0.008 a^d N$, is
$$
D_\pm=-\partial_P(PJ_\pm)=-\langle\log(1\pm t)\rangle.
$$
Both statistics are nonnegative by convexity. Both are quadratic at small t, with contrast starting at cubic order. Their series are evaluated through order 25 after removing the exactly zero linear term. Since $|t|\le0.2$, each omitted tail is below $0.2^{26}/(26\cdot0.8)$ apart from floating point error.

At $(1,1,d-2)$ the X and Y orders contribute equally, independent of the W steps. The two D values are 0.005680 and 0.006505. Their absolute difference divided by their average is 13.5%. The unnormalized probe response still contains $a^d N$ and tends to zero.

For $B=J$ or D, define a shell contrast
$$
R=\frac{\sum_i w_i|B_+(i)-B_-(i)|}{\sum_i w_i[B_+(i)+B_-(i)]/2}.
$$
This prevents cancellation between detectors. Choose $w_i=1$ or $N_i$ for equal or incident-amplitude weighting. The signed contrast is also recorded. At distance 240, J contrasts are 0.0177% and 0.00110% respectively. Even the denominators are small. For D at that distance the incident-weighted mean correction is only $9.08\times10^{-45}$.

## Why the shell contrast vanishes

By path reversal and reflection the residue counts for coordinate sign changes are cyclic shifts of the positive-coordinate counts. It suffices to use $x,y\ge0$, $n=x+y$, and multiply by the appropriate sign multiplicities. W interleavings cancel in $p_j$. Write $M=\binom nx$. The residue counts are the coefficients modulo $q^5-1$ of the inversion polynomial of X,Y words, equivalently the Gaussian binomial. The last step either comes from $x-1,y$ or adds x to the residue from $x,y-1$. This is the recurrence used in the code.

Here is a bound on nonuniformity. At any nontrivial fifth root q, write $n=5b+r$, $x=5c+s$ with remainders below five. In the generating product
$$
\prod_{j=0}^{n-1}(1+q^j t)=(1+t^5)^b\prod_{j=0}^{r-1}(1+q^j t),
$$
the coefficient of $t^x$ equals the Gaussian binomial times a unit phase. This follows by expanding over subsets and subtracting $x(x-1)/2$ from their summed indices to count exchanges. The coefficient vanishes if $s>r$. Otherwise its magnitude is at most $6\binom bc$. By selecting c positions independently from five blocks of size b and s from the remainder, $M\ge\binom bc^5$. Dividing by M and applying the five-term inverse Fourier transform yields $\max|t_i|=O(M^{-4/5})$ since S has zero mean. Hence each absolute contrast is $O(M^{-12/5})$.

When $x=0$ or $y=0$, the detector sees a permutation of the original gains. The contrast is zero and its denominator contribution is a positive constant. For $0<x<n$, the terms $x=1,n-1$ give $O(n^{-12/5})$ combined. The others give $O(n\binom n2^{-12/5})$. Summing over n converges. The fixed pair $(1,1)$ supplies a nonzero lower bound to the numerator. The denominator grows linearly with distance from the coordinate planes, since the remaining terms scale as $O(M^{-8/5})$ and are summable by the same argument. Thus **equal-weight R is of order $1/d$**.

With signal weights $N=\binom dn M$, the coordinate planes alone give a denominator of order at least $2^d$. For each n the interior sum of M times contrast is $O(n^{-2})$. Indeed for $x=1,n-1$ the geometric sum of q powers is bounded, giving $t=O(1/n)$. For $x=2,n-2$ use $O(\binom n2^{-7/5})$ and for all remaining terms $O(n\binom n3^{-7/5})$. Averaging with binomial weights gives **signal-weighted R at most of order $1/d^2$**. The range $n<d/4$ has exponentially small binomial probability, and the remaining terms satisfy the bound directly.

## Controls and limits

Run `python3 run.py` to regenerate `results.json`. All first arrivals through distance four were independently checked using direct nonlinear evolution on the 4,500-site periodic graph. For the 129 base sites and both signs the largest J discrepancy was $2.66\times10^{-13}$ or less. Centered differences at $P\pm0.000025$ gave D within $1.60\times10^{-9}$. Removing the twist erased the contrast. Repeated runs gave identical JSON.

This is a preparation-specific averaging law. The dominant denominator comes from directions with little mixing. Neither identical responses for all hidden states nor a universal gravitational coupling follows. Later wave packets, thresholds imposed by noise and other hidden preparations require separate tests.

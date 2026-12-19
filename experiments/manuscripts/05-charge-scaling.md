# Amplitude scaling of approximate rotation charge on odd cyclic field graphs

## Abstract

A cyclic array admits discrete translations, yet a wave initially occupying its first Fourier harmonic can approximately conserve the charge associated with continuous phase shifts. We calculate the leading power of the fractional charge variation at fixed time for a family of quartic interactions. On $N=2K+1$ sites a pure fundamental launch gives power $N-2$. Adding harmonic $k$ at fixed relative amplitude gives power $2\lfloor K/k\rfloor$ reduced by one if $k$ divides either $K$ or $N$. For fifteen sites, adding harmonic five gives power one, while adding harmonic six gives power two. The latter involves a product whose initial labels sum to zero before intermediate reduction modulo fifteen. We give a counting and noncancellation argument under explicit spectral and phase assumptions. High-precision site evolution, radial propagation and exact integer Taylor coefficients test different parts of the argument. The result concerns a particular charge on bounded time intervals and supplies no uniform lifetime estimate.

## 1. Observable and scope

Discrete rotations constrain wave interactions by conservation of mode labels modulo the order of the group. [Ferrando](https://arxiv.org/abs/nlin/0411059) studied angular Bloch momentum in nonlinear systems with discrete rotational symmetry. Another relevant problem is how nonlinear excitation spreads between normal modes, as in the [study of localized periodic solutions of Fermi–Pasta–Ulam chains](https://doi.org/10.1103/PhysRevE.73.036618). [Lou, Sandvik and Balents](https://arxiv.org/abs/0704.1472) examined the length scale over which continuous symmetry appears in an anisotropic statistical system. Our variable is the amplitude of initial data in a deterministic initial-value problem. We study a signed rotation charge, whose variation the discrete symmetry permits. We make no priority claim.

Let $X_j$ be real variables indexed by $j$ modulo $N$, with $N$ odd and at least five. Write $M$ for a real symmetric circulant matrix with $M1=0$ and nonzero-mode eigenvalues $\lambda_m=\omega_m^2>0$. Use the site average for the inner product. Products are pointwise. The potential and equation are

$$
V=\tfrac18\langle X^2,M X^2\rangle,\qquad
\ddot X=-\tfrac12 X M(X^2).
$$

The vacuum is $X=1$. Use the Fourier convention

$$
X_j=\sum_{m=-K}^{K} q_m e^{2\pi i m j/N},\qquad
q_{-m}=\overline{q_m}.
$$

Multiplying each $q_m$ by $e^{im\theta}$ preserves the energy for $\theta$ an integer multiple of $2\pi/N$. The associated continuous rotation would conserve, up to normalization,

$$
J=-\sum_{m=1}^{K}m\,\operatorname{Im}(\overline{q_m}\dot q_m).
$$

This definition uses the centered integer representatives. A change of representatives can change the continuous transformation while preserving the discrete one. All conclusions concern this fixed choice. We neither assign electric charge to the wave nor assume that $J$ is the most slowly varying observable.

## 2. Fixed-window exponent

Set $q_0(0)=1$ and $\dot q_0(0)=0$. Excite mode one and optionally mode $k$, where $1\le k\le K$. For each excited positive mode impose $q_m(0)=a_m A$ and $\dot q_m(0)=-i\omega_m a_m A$ with fixed $a_m>0$. Include their conjugates, with all remaining data zero. Count mode one only once if $k=1$. Assume $\omega_k\ge\omega_1$.

**Claim.** For each fixed $T>0$ and fixed graph, as $A$ decreases to zero,

$$
\epsilon_T=\max_{0\le t\le T}\left|\frac{J(t)-J(0)}{J(0)}\right|
=\Theta(A^p),\quad
p=2\lfloor K/k\rfloor-\mathbf{1}_{\{k\mid K\text{ or }k\mid N\}}.
$$

The indicator subtracts one if either divisibility condition holds. The constants implicit in this estimate may depend on the graph, observation interval and amplitude ratios. For $k=1$ the formula gives $N-2$. For $k=K$ it gives one. The smallest test of these two regimes is the five-site ring.

### 2.1 Which terms can change the charge?

Define the ordinary convolution $C_j=\sum_{a+b=j}q_aq_b$ over signed indices without modular reduction. The Fourier coefficient of $X^2$ at $1\le j\le K$ is $C_j+\overline{C_{N-j}}$. The two terms rotate at different rates. Differentiating the cross term in the potential gives

$$
\dot J=-\frac N4\sum_{j=1}^{K}\lambda_j\operatorname{Im}(C_j C_{N-j}).
$$

Thus every contributing product has four signed indices summing to $N$ or its conjugate. No quartet can reach $2N$. If only mode one is injected, a label $j$ requires at least $|j|$ launch factors. The first possible torque degree is $N$, while $J(0)=A^2\sum_m m\omega_m a_m^2$ over the excited positive modes. The lower bound on degree alone does not establish a nonzero coefficient.

### 2.2 Counting with two initial modes

Expand in $A$ at the vacuum. For the finite system, polynomial dynamics and continuous dependence about an equilibrium give an analytic expansion on each fixed finite interval for sufficiently small $A$. A degree-$d$ term has $d$ initial labels in $\{1,-1,k,-k\}$. Their sums are reduced to the centered representatives at each internal product. We call the four groups of initial labels contributing to a potential term its four factors. A group can be empty for the vacuum.

Put $L=\lfloor K/k\rfloor+1$. At least $L$ labels are needed to leave the centered range. The quartet

$$
(0,(L-1)k,k,N-Lk)
$$

costs at most $2L$ labels, by using $L$ negative copies of $k$ for the last factor. It suffices to analyze this budget. The unreduced sum $S$ is one of $-N,0,N$, since $2Lk\le4K<2N$.

* If $S=0$, some group must cross below $-K$ and its complement must exceed $K$. Each costs at least $L$.
* If $S=-N$, two upward reductions are necessary. At least three factors are nonzero since $2K<N$. No one group can use more than $2L-2$ labels, so it cannot require two reductions. Two groups with $L$ labels each would leave no third nonempty group.
* If $S=N$, at least $2L-1$ inputs are necessary. At that degree replacing all inputs by $+k$ leaves a surplus at most $k-1$. For $k>1$ the only possibilities are all $+k$, or all $+k$ except one $+1$. These correspond respectively to $k$ dividing $N$ or $K$. Quartets realizing the costs are $(0,(L-1)k,(L-1)k,k)$ and $(0,K,K,1)$. For $k=1$, use $N$ copies of $+1$.

If neither divisibility condition holds, the budget $2L$ is needed. Write $K=(L-1)k+r$ with $1\le r<k$. For $S=N$ the surplus is at most $2k-3$, allowing at most one replacement by $+1$ or $-1$. For $S=0$, crossing the edge of the centered range with exactly $L$ terms requires identical extremal labels. The negative group therefore contains $L$ copies of $-k$, balanced by $L$ copies of $+k$ elsewhere. This is why searching only for an unreduced sum of $N$ can miss the leading degree.

### 2.3 Why the leading coefficient survives

Consider the short-time Taylor series at $t=i\tau$. Continue the signed Fourier coordinates separately, using $q_{-j}(i\tau)=q_j(-i\tau)$ for these initial phases. The acceleration in imaginary time has positive convolution weights. A minimal group cannot contain a nonempty zero-sum subsequence modulo $N$, since deleting it would lower the degree. Combining two nonzero factors using one vacuum factor gives a positive coefficient by placing a nonzero factor and the vacuum inside $M$. Thus a positive-weight sequence of interactions exists for each minimal group.

For each term in the iterated acceleration write its earliest powers as $a\tau^n(1+b\tau+\cdots)$, with $a>0$ and $n$ even. For a launch factor $b$ is the corresponding signed frequency. Products add the $b$ values. Integrating a source twice multiplies its $b$ by $(n+1)/(n+3)$. Linear propagation corrections begin two orders later.

For $S=N$, a factor composed only of $+k$ inputs has $b\ge2\omega_k/3$. For a first combination this follows from two positive inputs and the factor $1/3$. For a combination containing an already generated input, $n\ge2$ in the source, giving at least $3/5$ times the sum of two such lower bounds. A factor with the sole negative input $-1$ has $b\ge-\omega_1$. At least two other factors use only positive $k$. Hence the product has $b\ge4\omega_k/3-\omega_1>0$. Terms with no negative input have positive $b$ directly.

For $S=0$ set $h=N-Lk$. Let $u$ be the degree-$L$ coefficient in mode $-h$ made from $L$ positive $k$ inputs. Then $u''=\lambda_h u+F$ with zero initial data, where $F$ combines the proper partitions of those inputs. The unique folded negative group contributes $u(-\tau)$. Differentiating the potential with respect to this factor leaves precisely the nonlinear source $F$ up to a common positive normalization. There is no linear term with three nonempty surface factors. The total contribution of this class is therefore proportional to $F(\tau)u(-\tau)$. If $F=a\tau^n(1+b\tau+\cdots)$, its product with the reversed response has first odd relative coefficient $2b/(n+3)>0$.

The earliest odd terms from the two classes have the same sign. Subtracting the time reversal in the torque consequently leaves a nonzero analytic coefficient at the predicted degree. Its time integral is nonzero somewhere in every fixed window of positive duration. Dividing by $J(0)$ gives the claimed exponent. A [second derivation](../round1175/review/report.md) averages over the initial phase of mode $k$ to isolate the zero-sum class.

## 3. Numerical tests

The nearest-neighbor eigenvalues are proportional to $\sin^2(\pi j/N)$, normalized to $\lambda_1=(5-\sqrt{5})/16$. For radial tests the initial peak cosine amplitude is $0.009208151015845567$ divided by a specified factor. Both modes use a Gaussian of width 70. The measured power is the logarithm of the ratio of successive fractional peaks divided by the logarithm of the amplitude ratio. The observation window ends at 100. The code measures charge between adjacent leapfrog levels.

![Measured peak ratios at amplitude divisors 16 and 32 for radial propagation. The second launch adds the highest harmonic with equal amplitude.](figures/charge-scaling.png)

| Sites | Single-mode reduction | Mixed reduction | Predicted single power |
|---:|---:|---:|---:|
| 5 | 8.005 | 2.00014 | 3 |
| 7 | 31.970 | 2.00004 | 5 |
| 9 | 127.945 | 2.00008 | 7 |
| 11 | 512.969 | 2.00033 | 9 |

The [radial experiment](../round1160/cycles/report.md) retained these powers when second-neighbor bonds contributed 35% of the lowest squared frequency. A separate [mixed-mode test](../round1163/launch/report.md) checked 35 choices across odd sizes 11 through 19. The largest exponent discrepancy was 0.002421. At $N=15$ the exponents in increasing order of $k$ were consistent with 13, 6, 3, 2, 1, 2 and 1. The sixth harmonic gives an instructive case. Two negative sixes generate mode three modulo fifteen. The labels six, six and three then reach fifteen at a cost of four inputs whose original total is zero.

The radial code sums the torque to avoid subtracting nearly equal charges. A [homogeneous calculation](../round1162/winding/report.md) instead evolved real sites at high precision and subtracted direct charge readings. Across 35 cases its largest exponent discrepancy was 0.003292. At nineteen sites the smallest pure launch gave a peak near $7.17\times10^{-88}$ with 140 decimal digits. The exponent was stable when arithmetic precision increased, although temporal resolution still affected peak magnitudes. An additional [integer Taylor calculation](../round1175/review/report.md) checked leading degrees, time orders and signs in 234 cases. These are separate computational methods within one project.

## 4. Limits and interpretation

The total-charge argument extends to a fixed spatial discretization with a common self-adjoint spatial operator annihilating constants, positive spatial weights and a common nonnegative, nonzero launch profile. Spatial propagation enters two time powers later in each generated coefficient. At the first surviving time power each local contribution acquires the profile raised to the total input degree, so summation preserves the sign. A restricted spatial region can exchange charge through its boundary. Component-dependent spatial couplings can themselves break the rotation.

The [full arithmetic graph test](../round1176/embed/report.md) gives a precise embedding at five sites. With the two-generator Heisenberg Laplacian divided by eight, fields depending only on the first coordinate evolve by the cycle equation. The second generator leaves that coordinate unchanged. For two amplitudes and two preparations the 125-component radial solutions matched the reduced charge peaks within 1.2 parts per billion relative. This does not make the whole system equivalent to a cycle. Averaging over all other coordinates erases an entire frequency band used to identify the group. A ten-percent perturbation of spatial coefficients depending on the first label retained the five-component subspace while increasing the fractional peak from 1.68 to 293 parts per million.

A [heterogeneous spatial test](../round1177/full/report.md) used a repeated, balanced 1,000-bond sequence from the arithmetic transport model. At fixed spacing the linearized system alone changed the charge by a measurable fraction. The peak fell from 771 parts per million with 1,000 cells to 1.81 with 64,000 at fixed physical length. At the smallest nonzero amplitude tested on each mesh the nonlinear trace matched the linear trace within 0.20% of the linear peak. The homogeneous reference recovered the eightfold reduction. This experiment used a different spatial packet, a 32-unit window and a charge summed over all translation orbits. It illustrates why the common spatial operator is a substantive assumption in the theorem.

The order of limits matters. A fixed fraction of highest-mode contamination can eventually yield linear scaling even when the pure power is large. [Small contamination tests](../round1164/leak/report.md) found a slow crossover. Further, modifying the observable can suppress rapid oscillations for particular preparations, as shown by the [reversible correction test](../round1154/dressed/report.md). None of these estimates is uniform as the observation time grows. They do not imply an exact continuous symmetry, long-term stability of a localized wave or a corresponding law for physical electric charge.

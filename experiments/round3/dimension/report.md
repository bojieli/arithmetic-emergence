# Can diffusion reveal a hidden fourth direction?

**Answer.** Only with sufficient access to the memory. A return detector sensitive to complete rotations can separate a long-period finite model from its infinite lift. Recording all three lamp values and the visible rotor heading continuously, even without noise, cannot separate them at all. The diffusion model and the detector are explicit experimental assumptions.

## Process and no-go result

Use the three signed lamps and rotor from round 2. Write the rotor as $j=3n+h$, heading $h=0,1,2$. The winding n is either taken modulo P or retained as an unbounded integer. A walker edits the current lamp by ±1 at rate one per sign. Each edge between successive j carries rate one in both directions except edges linking heading 2 to the next heading 0, which carry $g=1/L$ for seam cost $L\ge1$. These are continuous-time exponential rates chosen for this experiment. A graph distance alone does not prescribe physical rates.

**No-go.** Project the walk onto the three lamp values and h. All possible jump rates and projected updates depend only on those variables. Couple all P using the same initial heading, lamp values and successive reaction choices and exponential waiting times. Every projected history then coincides path by path. Consequently any inference procedure based solely on those histories has identical outcome distributions under all P. An instrument that records every movement may reconstruct the *lifted* winding from its own records, but that reconstruction is identical under both models and cannot tell which windings the system identifies. A memory-sensitive state comparison is an additional observable.

## Exact long-time exponents

Take a Fourier mode with three lamp momenta k and winding phase θ. The positive generator is

$$
K(k,θ)=
\begin{pmatrix}
1+g&-1&-g e^{-iθ}\\
-1&2&-1\\
-g e^{iθ}&-1&1+g
\end{pmatrix}
+\operatorname{diag}(2-2\cos k_h).
$$

For finite P use $θ=2πl/P$ for $l=0,\ldots,P-1$. On the infinite lift integrate θ uniformly over the circle. Take the starting heading uniformly and ask for a return to that same initial state. Full return probability is the average of $\operatorname{tr}(e^{-tK})/3$ over all four frequencies, with normalized measure. Each lamp contributes its own Fourier variable.

The form is a three-site path Laplacian plus a positive twisted seam edge and nonnegative diagonal terms. The lowest eigenvalue vanishes only at all zero frequencies. The higher two are at least 1 by comparison to the path Laplacian. For k zero the eigenvalues satisfy

$$
λ^3-(4+2g)λ^2+3(1+2g)λ-2g(1-\cos θ)=0.
$$

The zero-frequency eigenvector is constant. First-order perturbation in the lamp diagonal contributes $|k|^2/3$. Implicit differentiation of the polynomial gives winding stiffness $D=g/[3(1+2g)]=1/[3(L+2)]$. Complex conjugation ensures evenness in θ and each lamp frequency enters by its cosine. Thus the simple lowest band for fixed L is

$$
λ_0=|k|^2/3+Dθ^2+O_L((|k|+|θ|)^4).
$$

Off a neighborhood of the origin compactness gives a strictly positive minimum. Inside, the positive quadratic term bounds the rescaled heat kernel by an integrable Gaussian. Substitution of momenta divided by $\sqrt t$ and dominated convergence give

$$
p_P(t)\sim\frac{1}{3P}\left(\frac{3}{4πt}\right)^{3/2},\qquad
p_\infty(t)\sim\frac13\left(\frac{3}{4πt}\right)^{3/2}(4πDt)^{-1/2}.
$$

Their limiting spectral dimensions, defined by $2\log_2[p(t)/p(2t)]$, are three and four. At fixed L, as P and t grow with $Dt/P^2\to u>0$, the ratio to the infinite-lift return approaches

$$
\sqrt{4πu}\sum_{l\in\mathbb Z} e^{-4π^2 u l^2}.
$$

This follows by using centered discrete winding frequencies in the same Gaussian limit. The summands are dominated by a constant times a decaying Gaussian in l. The limit tends to one at small u by ordinary Riemann sums, and to $\sqrt{4πu}$ at large u. Thus winding saturation is diffusive in the period. This joint limit holds for fixed L and need not describe the early regime at a high seam cost.

## Finite-scale detector

Sum over all lamp outcomes and ask only whether the complete rotor, including winding, returns. The resulting probability $H_P(t)$ uses exactly k = 0 in the trace above. For fixed parameters its return exponent approaches 0 for finite P and 1 for infinite P. This is the **excess exponent of a marginal**. It must not be added to three as an exact finite-time formula for full return, since edit counts and rotor visits are correlated.

The table is $2\log_2[H_P(t)/H_P(2t)]$. Each entry uses the indicated time and its double.

|L|P|64|4,096|65,536|1,048,576|4,194,304|
|---:|---:|---:|---:|---:|---:|---:|
|1|1|0|0|0|0|0|
|1|64|1.001417|0.070068|0|0|0|
|1|∞|1.001417|1.000022|1.000001|1.000000|1.000000|
|1,023|64|0.116503|1.103965|1.004285|0.200466|0.000011|
|1,023|∞|0.116503|1.103965|1.004285|1.000263|1.000066|
|1,048,576|∞|0.000117|0.007499|0.116470|1.072836|1.104373|

Three failure modes are visible. A rare seam makes infinite memory look finite. A long period makes finite memory look infinite. During crossover even the marginal exponent can exceed one. This behavior requires no extra noninteger coordinate. At time t the probability of any seam traversal is bounded by $t/L$ from the maximum instantaneous seam rate. Thus changing L can hide the direction from any fixed finite-duration experiment.

## Binary test with predicted error rates

Fix L = 1,023, compare P = 64 and the infinite lift, and prepare 20,000 independent runs with fresh uniform headings. After $2^{24}$ time units count how often the full rotor matches its own initial state. Classify at least 60 returns as P = 64. The respective return probabilities are 0.00520833 and 0.00127304, giving means 104.17 and 25.46. For Bernoulli rate p and threshold fraction a, the one-sided Chernoff bound is

$$
\exp\left(-N\left[a\log(a/p)+(1-a)\log((1-a)/(1-p))\right]\right).
$$

It follows by applying the exponential Markov inequality to the sum, whose moment generating function is $(1-p+pe^s)^N$, and optimizing the sign-appropriate s. Moving the computed probabilities $10^{-9}$ toward the threshold gives model bounds below $1.49\times10^{-5}$ for falsely declaring infinite and $4.48\times10^{-8}$ for falsely declaring finite. The small margin is a numerical allowance, not a measurement calibration. These are design predictions under two specified hypotheses and independent trials. They neither identify arbitrary unknown periods nor constitute a hardware result. In particular, finite data cannot certify infinity without restricting the alternative class.

## Numerical controls

Run python3 run.py in this directory to regenerate results.json. The program solves the smallest cubic root by bisection on [0,1]. For $t\ge64$ omitted bands contribute at most $2e^{-t}/3$ in absolute probability. The independent test exponentiates the full finite rotor transition generator by a Poisson series at short time followed by repeated squaring. Across 27 checks for L = 1, 2, 1,023, P = 1, 2, 4 and t = 64, 512, 4,096 the largest absolute discrepancy was $4.35\times10^{-13}$.

For the infinite rotor use an M-period approximation. Its excess return probability is at most the probability of winding to an image at distance at least M in the harmonic coordinate $x=n+h/(L+2)$. Its instantaneous drift is zero, absolute jump size at most one and quadratic variation rate at most $b=(L+1)/(L+2)^2$. For either sign the exponential generator divided by the exponential is bounded by $b(e^s-1-s)$ for positive s, by Taylor expansion and drift cancellation. Hence the exponential moment of the displacement is at most $\exp(tb(e^s-1-s))$. Using $e^s-1-s\le s^2/[2(1-s/3)]$ for $0<s<3$ and $s=M/(tb+M/3)$ gives the two-sided bound $2\exp[-M^2/(2(tb+M/3))]$. Choosing $M=\lceil\sqrt{100tb}+60\rceil$ keeps this below $10^{-20}$ at every tested point. This bounds image contamination, separately from floating-point rounding.

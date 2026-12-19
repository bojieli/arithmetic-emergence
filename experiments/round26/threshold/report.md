# Can instability amplify a sum selectively?

Changing the ring circumference can make harmonic 3 the fastest growing perturbation of a uniform rotating field. With only labels 1 and 2 supplied, however, almost all the initial departure from the uniform field goes into the pair ±2. Later, a strong output at 3 can occur even with input 2 missing. The time of measurement and the seed spectrum are crucial.

## A restriction on all positive sums in the instability band

Use the Gaussian subsystem of round 21. At $N$ periodic sites with spacing $h=L/N$, the rotating field obeys

$$
\ddot u_j=(u_{j+1}+u_{j-1}-2u_j)/h^2-bu_j+a u_j\log|u_j|^2,
\quad a=0.1,\quad b=1.3.
$$

Its three external coordinates retain the same stationary Gaussian envelope throughout. The exact uniform pump is $u=e^{i\sqrt b t}$. Put $u=e^{i\sqrt b t}(1+x+iy)$ with real perturbations and write $D_k=4\sin^2(\pi k/N)/h^2$. Linearizing the real and imaginary equations for time dependence $e^{\lambda t}$ gives

$$
(\lambda^2+D_k-2a)(\lambda^2+D_k)+4b\lambda^2=0.
$$

The growing root exists exactly at $0<D_k<2a$, with

$$
\lambda_k^2=\frac{D_k(2a-D_k)}
{D_k+2b-a+\sqrt{(2b-a)^2+4bD_k}}.
$$

For fixed $N$ the threshold is $L>2N\sin(\pi k/N)/\sqrt{2a}$. For label 3 the continuum threshold is 42.15. Differentiating the root with respect to D gives maximum growth $a/(2\sqrt b)$ at $D=a-a^2/(4b)$. The optimum circumference for 3 is approximately 60.2 in the continuum.

Two restrictions follow for positive integer inputs with $r+s\le N/2$. Whenever the sum is unstable, both inputs and every intervening lower nonzero harmonic are unstable. Moreover $\lambda_k/k$ strictly decreases in the unstable band. Indeed $\sqrt{D_k}/k$ decreases by the monotonicity of sine divided by its argument, and $\lambda_k^2/D_k$ decreases because its numerator decreases while the denominator increases. Thus

$$
\lambda_{r+s}<\lambda_r+\lambda_s\le 2\max(\lambda_r,\lambda_s).
$$

For distinct inputs of order $\epsilon$, the directly seeded perturbations start at first order. The sum begins at second order from the product term in the force expansion. Its homogeneous growth from such a seed cannot beat the fastest input to a fixed amplitude in the small-seed limit within linear theory. The quadratic source can also grow at the **combined** rate of both inputs. This comparison concerns early growth with nonzero projections onto growing modes. It places no bound on later nonlinear exchange or on other backgrounds.

## Numerical tests

Initialize $u_j=1+\epsilon\sum_{k\in S}e^{2\pi i k j/N}$ and $\dot u_j=i\sqrt b u_j$. In the results file the mask is $\sum_{k\in S}2^k$. Use $\epsilon=10^{-4}$ unless specified. There is no further forcing or mode filtering. Measure $f_k=|U_k|^2/\langle|u|^2\rangle$ using site-averaged Fourier coefficients. These are fractions of instantaneous squared field norm. Energy has an additional interaction contribution. Onset is the first integer time with $1-f_0>0.05$, sampled through 600.

**Threshold control.** With only 3 added, the initial field has threefold symmetry on both grids. Lower unstable labels 1 and 2 are excluded by this symmetry. At $L=42$ the largest departure was below one part per million. At 43 it reached 11.2% before falling to 0.60%. With both 1 and 2 present, onset occurred at 185 and 186 respectively, even though 3 crosses its threshold between these circumferences. At $L=12$ neither input is unstable and departure stayed below $3\times10^{-8}$.

**Tuning for 3.** At $L=60$ the predicted amplitude growth rates for 1 through 4 are 0.02032, 0.03668, 0.04385 and 0.02851. With 3 alone, fitting half the logarithm of $f_3+f_{-3}$ at integer times 60 through 140 gives 0.043848 against 0.043852 predicted. Positive slopes in this short window for oscillatory modes can reflect transients. Stability is determined by the roots above. With all six positive labels 1 through 6 seeded equally, ±3 hold 89.3% of the departure at onset. Thus tuning can favor a directly seeded label.

**Generating 3.** With only 1 and 2 seeded at $L=60$, onset occurs at 215. The pair ±2 holds 98.65% of the departure and +3 only 0.00853%. Reducing the seed by a factor of ten delays onset to 278. Increasing it tenfold advances onset to 152. Both 63-unit shifts agree with $\log(10)/\lambda_2=62.8$. At time 100, +3 has fraction $5.52\times10^{-12}$ with both inputs and $9.81\times10^{-21}$ with only 1.

**Saturation and false positives.** For the two-input launch, departure reaches 97.53% at 271 and later falls to 20.62%. The largest sampled +3 fraction is 11.83% at 597. With only input 1, +3 reaches 19.32% at 531. Only input 2 preserves even labels and leaves +3 below $10^{-30}$. The unperturbed pump stays uniform to roundoff. These finite-window peaks depend on sampling, and the two-input peak lies close to the final time. They show why a late high amplitude alone cannot identify the input pair.

## Checks

Run `python3 run.py` with a C++17 compiler. The 18 deterministic runs use symmetric fourth-order Yoshida steps. The base grid has $N=3L$ with 12 steps per time unit. The code monitors the site averages

$$
E=\tfrac12\left\langle |\dot u|^2+|u_{j+1}-u_j|^2/h^2+
(b+a-a\log |u|^2)|u|^2\right\rangle,\qquad
Q=\langle\operatorname{Im}(\bar u\dot u)\rangle .
$$

Across all runs maximum sampled relative drift is below $2\times10^{-7}$ for energy and $2\times10^{-14}$ for charge. Halving the step at 60 reduces two-input energy drift from $1.29\times10^{-7}$ to $8.03\times10^{-9}$. Doubling the sites as well keeps onset at 215 and moves the +3 fraction at onset from $4.411\times10^{-6}$ to $4.425\times10^{-6}$. The late peak shifts from 11.83% to 11.28%. The early competition is better resolved than the long-time maximum.

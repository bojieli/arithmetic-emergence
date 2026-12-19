# Can a local observer distinguish the period without taking derivatives?

A real perturbation of a single vertex and 96 noisy readings at the same vertex recovered 6,861 of 7,000 hidden periods between 10 and 16. Independent measurement noise had standard deviation 0.01 in units of initial amplitude. The observer knew the equation, clock, gain, launch state and list of candidate periods. Uniformly exciting every internal residue instead leaves the observer at chance, even with perfect timing.

## Observable

Write $\psi=1+u+iv$ for the period-p graph with positive six-neighbor Laplacian L and $i\dot\psi=L\psi+(|\psi|^2-1)\psi$. Infinitesimal real kicks with $u(0)=\delta_o$, $v(0)=0$ give a normalized real return
$$
r_p(t)=\langle\delta_o,\cos(t\sqrt{L(L+2)})\delta_o\rangle.
$$
This is the derivative with respect to launch amplitude, normalized to unit initial response. The time series itself is sampled directly. No temporal derivatives, finite-amplitude fits, or inferred phases enter the decision. The vertex o includes the central residue z = 0. A uniform kick across all z with initial amplitude one per residue stays in the neutral sector and gives the same single-residue response for all p. The total injected norm for that control varies with p. No information from the preparation cost is supplied.

## Infinite-graph computation

Put $B=(X+X^{-1}+Y+Y^{-1})/4$ for XY adjacency divided by four. After Fourier transform along W, $L=6-4B-2\cos w$. Compute Chebyshev moments $m_j=\langle\delta_o,T_j(B)\delta_o\rangle$. Odd moments vanish by XY parity. Even moments equal $2\|T_{j/2}(B)\delta_o\|^2-1$, so the largest required walk radius is 127. The code updates the exact finite support using the three-term recurrence and periodic residue indices.

At midpoint angles $\theta_i=\pi(i+1/2)/N$ use XY weights $(1+2\sum_{j=1}^{N-1}m_j\cos(j\theta_i))/N$. This integrates the degree N−1 cosine interpolant exactly against the local spectral measure. Average W on the same angular grid with equal weights. For each frequency a two-term time recurrence evaluates the cosine at consecutive eighths of one time unit.

At times 0 through 12 the maximum change relative to N = 256 was 0.0471 at N = 32, $2.53\times10^{-7}$ at N = 64 and below $2.1\times10^{-13}$ at N = 128 and 192. The neutral trace also agrees within $2\times10^{-15}$ with separate direct three-dimensional momentum quadrature at times 1, 6 and 12. Convergence checks do not cover model error.

## Noisy identification

Use N = 256 to synthesize observations and N = 128 to build seven noiseless templates. For each hidden integer generate 1,000 independent noise records per horizon. Use the same Gaussian draws across noise levels within each horizon. At times $1/8,2/8,\ldots,T$ subtract each template from the observations and select the smallest sum of squared residuals. Under equal priors and independent Gaussian noise this maximizes likelihood. The source code embeds the C++17 implementation. Run python3 run.py to regenerate traces, scores and confusion matrices.

At noise standard deviation 0.01, success rises from 18.73 percent for T = 4 to 90.93 percent for T = 8 and 98.01 percent for T = 12. At T = 12 the closest pair is 13 and 14, separated by 0.04232 in Euclidean record distance. Correct rates by true period range from 95.6 to 99.6 percent. Raising the noise standard deviation to 0.03 reduces overall accuracy to 57.14 percent. In the neutral control, for every noise draw assign the same received record to each of the seven possible truths once. Each draw then yields one correct decision, exactly the uniform-prior chance rate of 1/7. No classifier can improve expected accuracy with a p-independent likelihood and this prior.

This comparison demonstrates finite-time distinguishability in a specified family of graphs. It does not establish identification among arbitrary graphs or at uncalibrated coupling, clock rate, gain or preparation.

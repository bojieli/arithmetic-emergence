# A wave threshold predicts when the return dimension passes through four

At period 32 the return dimension measured between diffusion times 64 and 128 was 3.00494. At period 1024 the same measurement gave 5.01708. Holding period 1024 fixed and using times 1024 and 2048 gave 3.13320. This independent spectral test uses a smooth average of the spectrum, so it avoids choosing a sharp cutoff near a newly accessible band.

A more demanding prediction uses a time proportional to the period. Set $t_*=0.5567653463\,p$ from the limiting signed-area distribution below. The dimension measured between $t_*$ and $2t_*$ approaches four. For periods 32, 128, 512 and 1024, we obtained 4.09256, 4.02240, 4.00556 and 4.00278. There is no fitted parameter. At large p one can instead use the first hidden angular frequency of the round 10 linearized wave to predict this scale. The limiting product $t_*\,\omega_{\mathrm{hidden}}^2$ is 6.99652 in the specified units.

## What returns?

Use the positive six-neighbor Laplacian L on unbounded coordinates x,y,w and the residue z modulo p. X increases x by one. Y increases y by one and adds x to z. W increases w by one. The three reverse moves undo these changes. Write

$$
H_p(t)=(e^{-tL})_{00},\qquad d_p(t)=2\log_2[H_p(t)/H_p(2t)].
$$

The diagonal is the heat trace per vertex by translation symmetry of the group. The expansion of the exponential is also a walk with independent rate-one clocks for each oriented edge direction. The probability of returning in the three unbounded coordinates is $H_1(t)=W(t)^3$, with $W(t)$ the average of $\exp[-2t(1-\cos b)]$ over one full period in b. On such a path z is the signed area $\sum x\,\Delta y$ modulo p. Thus $H_p/H_1$ is exactly the conditional probability that p divides the area. The W coordinate cancels from this ratio.

This diagnostic uses an auxiliary diffusion time. The nonlinear complex wave of round 10 does not evolve by this heat equation. The common structure is its Laplacian, whose small eigenvalues give the wave frequencies $\omega^2=\lambda(\lambda+2)$. The round 11 gap estimate $\lambda_{\mathrm{hidden}}\sim 2\pi/p$ gives the product quoted above. Numerical here means a deterministic calculation in the model.

## The scaling function

For $t,p\to\infty$ at fixed positive $s=t/p$, the return law is

$$
32\sqrt{\pi}\,t^{5/2}H_p(t)\longrightarrow R(s)
=\sum_{j\in\mathbb Z}\mathrm{sech}^2\left(\frac{\pi j}{2s}\right).
$$

One way to derive this is to condition the continuous walk on the number of half-lazy planar steps, Poisson with mean $8t$. Indeed the half-lazy transition is $I-L_{XY}/8$. For n such steps, the planar return is asymptotic to $2/(\pi n)$ and the infinite-center return to $4/n^2$. The finite-center enhancement is the sum of squared hyperbolic secants with argument $4\pi j p/n$. The bridge and uniform Fourier tail estimates in emergence/spectral/spectral.md establish these statements using [Lévy's conditional area formula, equation 2.2](https://arxiv.org/pdf/1108.0768#page=6). The Poisson probability outside $|n-8t|\le t^{2/3}$ is exponentially small in $t^{1/3}$. Inside this interval every sequence has the same limiting n/p, so the limit holds uniformly there. Substitution of $8t$ and multiplication by $W(t)\sim(4\pi t)^{-1/2}$ gives the result. As an additional check, the first conditional area Fourier coefficient tends to $2\pi s/\sinh(2\pi s)$. At $s=1/2$ it was 0.291530 at p = 32 and 0.272623 at p = 1024, against 0.272029 predicted.

When $s\to0$ the sum tends to one. When $s\to\infty$ it is asymptotic to $4s/\pi$ by a Riemann sum. The limiting doubling dimension $5+2\log_2[R(s)/R(2s)]$ therefore goes from five to three. We found a root for dimension four by bisection in $[1/2,1]$, keeping terms through $|j|=\lfloor18s\rfloor$. The omitted terms are bounded by $8\exp[-\pi(\lfloor18s\rfloor+1)/s]/(1-\exp[-\pi/s])$. No uniqueness assumption is needed. For fixed finite p only the neutral sector survives asymptotically and $H_p(t)\sim(4\pi t)^{-3/2}/p$. The two extra powers come from the area constraint on returning walks. They do not identify two extra spatial axes.

## Independent spectral algorithm

Fourier transform in z and y. In sector k with Y momentum b the planar adjacency A has unit off-diagonal entries in x and diagonal $2\cos(b+2\pi kx/p)$. We approximate $\exp[-t(4I-A)/2]$ by a degree M Chebyshev polynomial in $A/4$, apply it to the delta vector, then take its squared norm. This is a direct spectral calculation with no wave mode cutoffs or fitted area law. The vector has support in $[-M,M]$. Its squared norm has Y harmonics of order at most 2M, so averaging over $2M+1$ equally spaced momenta is exact for the polynomial. Reflection allows folding the sum. Averaging over the p central sectors and multiplying by the independent W return gives the per-vertex answer. The 1024-point sector grid also contains every smaller dyadic grid, so those results share evaluations.

The angular function for the polynomial is $\exp[2t(\cos b-1)]$. Its Fourier coefficients are the probabilities for a difference of independent Poisson variables with means t. Taking $D=2M+1$ angular samples aliases the tails to frequencies inside $[-M,M]$. The uniform error is at most twice the tail mass, bounded by $4\exp[-I(M+1)]$ where $I(n)=n\,\mathrm{asinh}(n/(2t))-2t(\sqrt{1+(n/(2t))^2}-1)$. This follows by minimizing the exponential moment bound. We choose the first M with $I(M)\ge32$ in the main scan. A polynomial error ε contributes at most $2\epsilon+\epsilon^2$ to the squared norm. The W trapezoid misses at most the tail beyond $D-1$. For sector k put $u=2|\sin(\pi k/p)|$. The bound $L_{XY}\ge u/(1+u)$ from the commutator estimate in round 11 allows omitting terms with $tu/(1+u)>45$. The sum of their upper bounds is recorded in results.json. All these controls apply in exact arithmetic. Ordinary floating-point evaluation adds rounding error.

Raising the polynomial threshold to 44 and sector cutoff to 57 changed the heat diagonal by less than $2\times10^{-14}$ relatively across 54 comparisons. An independent check propagated exact integer planar walk counts modulo 8 for 0 through 48 actual moves, weighted by a Poisson law of mean eight at t = 2. The independent W contribution used balanced one-dimensional words with mean count four. Folding to periods 1, 2, 4 and 8 agreed within $5\times10^{-16}$ relatively. The midpoint calculations used thresholds 36 and 49. These are consistency checks at finite precision.

Run python3 run.py with a C++17 compiler to reproduce results.json. The scan contains 121 pairs of periods and times. The phase field for p = 1 is a placeholder since there is no nontrivial character. The computed_sectors field counts work on the shared grid. No statistical confidence interval applies.
